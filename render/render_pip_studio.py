import math, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
import pip as P
import sfx as SFX

W, H, FPS = 1080, 1920, 30

def render_studio_short(aud_mp3, out_mp4, beats, full_vo, accent=(255, 115, 0)):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    probe = subprocess.run([ff, "-i", aud_mp3], capture_output=True, text=True)
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", probe.stderr)
    dur = int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3)) if m else 16.0

    # Mix SFX into 48kHz stereo WAV
    wav_in = aud_mp3.replace(".mp3", "_in.wav")
    wav_mix = aud_mp3.replace(".mp3", "_mix.wav")
    subprocess.run([ff, "-y", "-i", aud_mp3, "-ar", "48000", "-ac", "2", "-f", "wav", wav_in],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    import wave
    with wave.open(wav_in, "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    base_st = np.frombuffer(raw, dtype=np.int16).astype(np.float32).reshape(-1, 2) / 32768.0
    bt = [i * (dur / len(beats)) for i in range(len(beats) + 1)]
    events = [(bt[i], "pop" if i > 0 else "whoosh", 0.85, 0.0) for i in range(len(beats))]
    events.append((max(0.0, dur - 0.15), "whoosh", 0.9, 0.0))
    mixed = np.clip(SFX.mix_events(base_st, events), -1.0, 1.0)
    pcm = (mixed * 32767.0).astype(np.int16).tobytes()
    with wave.open(wav_mix, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(48000)
        wf.writeframes(pcm)

    fp = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f_pill = ImageFont.truetype(fp, 38)
    f_head = ImageFont.truetype(fp, 74)
    f_cap = ImageFont.truetype(fp, 54)
    words = full_vo.split()
    chunks = [" ".join(words[i:i+3]).upper() for i in range(0, len(words), 3)]

    total_frames = max(1, int(dur * FPS))
    cmd = [
        ff, "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-", "-i", wav_mix,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    poses = list(P.POSES.keys())

    for fi in range(total_frames):
        prog = fi / total_frames
        frame = Image.new("RGB", (W, H), (14, 16, 24))
        d = ImageDraw.Draw(frame)

        d.rounded_rectangle([(W//2 - 210, 90), (W//2 + 210, 156)], radius=33, fill=accent)
        d.text((W//2, 123), "PIP EXPLAINS", font=f_pill, fill=(255, 255, 255), anchor="mm")

        b_idx = min(len(beats) - 1, int(prog * len(beats)))
        d.text((W//2, 310), beats[b_idx]["ost"], font=f_head, fill=accent, anchor="mm")

        pip_img, _ = P.draw_pip(660, st={
            "pose": P.POSES[poses[(fi // 45) % len(poses)]],
            "mouth": 0.4 + 0.4 * abs(math.sin(fi * 0.45)),
            "t": fi / FPS
        })
        frame.paste(pip_img, ((W - pip_img.width)//2, 540), pip_img)

        if chunks:
            cap = chunks[min(len(chunks) - 1, int(prog * len(chunks)))]
            d.text((W//2 + 4, 1524), cap, font=f_cap, fill=(0, 0, 0), anchor="mm")
            d.text((W//2, 1520), cap, font=f_cap, fill=(255, 255, 255), anchor="mm")

        d.rectangle([(0, H - 12), (int(W * prog), H)], fill=accent)
        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    proc.wait()
    for p in (wav_in, wav_mix):
        if os.path.exists(p):
            os.remove(p)

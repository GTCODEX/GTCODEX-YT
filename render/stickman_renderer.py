import math, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

W, H, FPS = 1080, 1920, 30
BG = (13, 17, 23)
WHITE = (245, 248, 255)
CYAN = (0, 229, 163)
RED = (255, 75, 85)

def lerp(a, b, t):
    return a + (b - a) * max(0.0, min(1.0, t))

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def draw_stickman(draw, cx, cy, t, mode="shock"):
    draw.ellipse([cx - 110, cy + 255, cx + 110, cy + 285], fill=(22, 28, 38))
    cy = cy + math.sin(t * 7.0) * 7
    head_r, neck_y, hip_y = 76, cy - 135, cy + 95
    sh_y = neck_y + 32

    draw.line([cx, neck_y - 18, cx, neck_y + 10], fill=WHITE, width=16)
    hx, hy = cx, neck_y - head_r - 8
    draw.ellipse([hx - head_r, hy - head_r, hx + head_r, hy + head_r], outline=WHITE, width=14, fill=BG)

    eye_y = hy - 8
    if (t % 2.1) > 1.98:
        draw.line([hx - 40, eye_y, hx - 14, eye_y], fill=CYAN, width=8)
        draw.line([hx + 14, eye_y, hx + 40, eye_y], fill=CYAN, width=8)
    else:
        er = 13 if mode == "shock" else 10
        draw.ellipse([hx - 28 - er, eye_y - er, hx - 28 + er, eye_y + er], fill=CYAN)
        draw.ellipse([hx + 28 - er, eye_y - er, hx + 28 + er, eye_y + er], fill=CYAN)

    draw.rounded_rectangle([hx - 52, eye_y - 22, hx - 6, eye_y + 22], radius=10, outline=CYAN, width=6)
    draw.rounded_rectangle([hx + 6, eye_y - 22, hx + 52, eye_y + 22], radius=10, outline=CYAN, width=6)
    draw.line([hx - 6, eye_y - 4, hx + 6, eye_y - 4], fill=CYAN, width=6)

    if mode == "shock":
        draw.ellipse([hx - 16, hy + 22, hx + 16, hy + 48], outline=WHITE, width=8)
    else:
        talk = abs(math.sin(t * 16)) * 12
        draw.ellipse([hx - 18, hy + 24, hx + 18, hy + 28 + talk], fill=WHITE)

    draw.line([cx, neck_y, cx, hip_y], fill=WHITE, width=16)

    if mode == "shock":
        ang = math.sin(t * 14) * 20
        lx1, ly1, lx2, ly2 = cx - 85, sh_y - 40, cx - 130, sh_y - 130 + ang
        rx1, ry1, rx2, ry2 = cx + 85, sh_y - 40, cx + 130, sh_y - 130 - ang
    elif mode == "point":
        pulse = math.sin(t * 10) * 16
        lx1, ly1, lx2, ly2 = cx - 75, sh_y + 55, cx - 45, sh_y + 130
        rx1, ry1, rx2, ry2 = cx + 110, sh_y - 25, cx + 235 + pulse, sh_y - 50
    elif mode == "explain":
        g = math.sin(t * 9) * 22
        lx1, ly1, lx2, ly2 = cx - 85, sh_y + 20, cx - 125, sh_y - 30 + g
        rx1, ry1, rx2, ry2 = cx + 85, sh_y + 20, cx + 125, sh_y - 30 - g
    else:
        wave = math.sin(t * 12) * 28
        lx1, ly1, lx2, ly2 = cx - 75, sh_y + 55, cx - 55, sh_y + 130
        rx1, ry1, rx2, ry2 = cx + 85, sh_y - 45, cx + 125 + wave, sh_y - 140

    draw.line([cx, sh_y, lx1, ly1, lx2, ly2], fill=WHITE, width=14, joint="curve")
    draw.line([cx, sh_y, rx1, ry1, rx2, ry2], fill=WHITE, width=14, joint="curve")
    draw.ellipse([lx2 - 14, ly2 - 14, lx2 + 14, ly2 + 14], fill=CYAN)
    draw.ellipse([rx2 - 14, ry2 - 14, rx2 + 14, ry2 + 14], fill=CYAN)

    lkx, lky, lfx, lfy = cx - 55, hip_y + 85, cx - 75, hip_y + 170
    rkx, rky, rfx, rfy = cx + 55, hip_y + 85, cx + 75, hip_y + 170
    draw.line([cx, hip_y, lkx, lky, lfx, lfy], fill=WHITE, width=16, joint="curve")
    draw.line([cx, hip_y, rkx, rky, rfx, rfy], fill=WHITE, width=16, joint="curve")
    draw.rounded_rectangle([lfx - 28, lfy - 6, lfx + 18, lfy + 16], radius=8, fill=CYAN)
    draw.rounded_rectangle([rfx - 18, rfy - 6, rfx + 28, rfy + 16], radius=8, fill=CYAN)

def render_stickman_short(aud_path, out_mp4, beats, full_vo):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    probe = subprocess.run([ff, "-i", aud_path], capture_output=True, text=True)
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", probe.stderr)
    dur = int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3)) if m else 15.0
    total_frames = max(1, int(dur * FPS))

    fp = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f_head = ImageFont.truetype(fp, 86)
    f_cap = ImageFont.truetype(fp, 52)
    words = full_vo.split()
    chunks = [" ".join(words[i:i+3]).upper() for i in range(0, len(words), 3)]

    cmd = [
        ff, "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-", "-i", aud_path,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out_mp4
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    modes = ["shock", "point", "explain", "cta"]

    for fi in range(total_frames):
        t = fi / FPS
        prog = fi / total_frames
        bi = min(len(beats) - 1, int(prog * len(beats)))
        mode = modes[min(len(modes) - 1, int(prog * len(modes)))]
        head = beats[bi]["ost"]
        col = RED if mode == "point" else CYAN

        img = Image.new("RGB", (W, H), BG)
        draw = ImageDraw.Draw(img)

        cx = 360 if mode == "point" else 540
        if mode == "point":
            pts = [(620, 900), (720, 980), (800, 920), (950, 1140)]
            draw.line(pts, fill=RED, width=16, joint="curve")

        draw_stickman(draw, cx, 1140, t, mode=mode)
        bbox = draw.textbbox((0, 0), head, font=f_head)
        draw.text(((W - (bbox[2] - bbox[0])) // 2, 260), head, font=f_head, fill=col)

        if chunks:
            ci = min(len(chunks) - 1, int(prog * len(chunks)))
            draw.text((W // 2, 1620), chunks[ci], font=f_cap, fill=WHITE, anchor="mm")

        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg failed")

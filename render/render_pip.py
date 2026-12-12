#!/usr/bin/env python3
"""ChannelOps "PIP EXPLAINS" Shorts renderer (from Day 3, Dec 3 2026).
Script (scripts.py, beats with pose) + voiceover -> 1080x1920 MP4 hosted by the animated mascot Pip
(lip-synced to the VO, blinking, pose changes, eye direction, bounce) + custom Pip thumbnails.

Algorithm-driven layout rules:
  - Frame 1 already shows Pip + the hook headline (no intro, no fade) -> fewer swipes in the first 1-2 s.
  - No on-screen progress bar and a short tail -> the Short loops straight back into the hook (APV > 100%).
  - Visual change every 1-3 s (pose switches, board animations, caption pops) to hold retention.
  - Series tag "PIP EXPLAINS - EP n" for recognisable recurring format.
  - Everything important stays inside the Shorts safe area (top 200px / bottom 380px / right 140px kept clear of key info).
Usage: python3 render_pip.py SH-015 [SH-012 ...]
"""
import sys, os, math, subprocess, json, wave
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render as R                       # shared helpers (fonts, timing, captions, background)
from pip import draw_pip, PipAnimator, mouth_envelope, POSES, EXPR, POINTS
import sfx as SFX
from scripts import SCRIPTS

W, H, FPS = 1080, 1920, 30
FF, AUD, OUT = R.FF, R.AUD, R.OUT
font, F_HEAVY, F_BOLD = R.font, R.F_HEAVY, R.F_BOLD
F_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
ease_out, ease_back, rounded, strip_emoji = R.ease_out, R.ease_back, R.rounded, R.strip_emoji

BOARD = (560, 770, 1020, 1330)          # data panel to Pip's left-of-screen right side
FEET_Y = 1345
MODES = {"center": (540, 650), "side": (295, 590)}  # (x, height)
DEFAULT_POSE = {"hook": "surprised", "text": "talk", "bars": "present", "bubbles": "point_right",
                "number": "excited", "vs": "point_right", "cta": "point_down"}
BOARD_KINDS = {"bars", "bubbles", "number", "vs"}


def decode_mono(path, sr=16000):
    r = subprocess.run([FF, "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def segments_for(beats, bt):
    segs = []
    for b, (t0, t1) in zip(beats, bt):
        poses = b.get("pose", DEFAULT_POSE.get(b["kind"], "talk"))
        poses = poses if isinstance(poses, list) else [poses]
        n = len(poses); d = (t1 - t0) / n
        board = b["kind"] in BOARD_KINDS
        for i, p in enumerate(poses):
            look = (0.85, 0.05) if board else (0.0, 0.0)
            lf = (0.0, -0.9) if (b["kind"] == "hook" and i == 0) else ((0.0, 0.7) if b["kind"] == "cta" else None)
            segs.append(dict(t0=t0 + i * d, t1=t0 + (i + 1) * d, pose=p, look=look, look_first=lf))
    return segs


# ---------------------------------------------------------------- board visuals
def draw_board(layer, d, beat, lt, accent):
    kind, data = beat["kind"], beat.get("data")
    x0, y0, x1, y1 = BOARD; bw = x1 - x0
    a_in = ease_out(lt / 0.35)
    if kind != "number":
        rounded(d, (x0 - 10, y0 - 10, x1 + 10, y1 + 10), 40, (255, 255, 255, int(26 * a_in)))
    if kind == "bars" and data:
        n = len(data); gap = 34; cw = (bw - 40 - gap * (n - 1)) / n; base = y1 - 120; maxh = 400
        mx = max(v for _, v in data)
        for i, (lab, v) in enumerate(data):
            p = ease_out((lt - 0.3 - i * 0.35) / 0.8)
            cx0 = x0 + 20 + i * (cw + gap)
            rounded(d, (cx0, base - maxh, cx0 + cw, base), 22, (255, 255, 255, 34))
            hh = maxh * v * p
            if hh > 20:
                col = accent if v == mx else (240, 240, 240)
                rounded(d, (cx0, base - hh, cx0 + cw, base), 22, col + (255,))
            lines = R.wrap(lab.upper(), F_BOLD, 30, cw + 20)[:2]
            f = font(F_BOLD, 30)
            for j, l in enumerate(lines):
                d.text((cx0 + cw / 2 - f.getlength(l) / 2, base + 16 + j * 36), l, font=f, fill=(255, 255, 255, 235))
    elif kind == "bubbles" and data:
        bh, gap = 112, 22; top = y0 + (y1 - y0 - (len(data) * bh + (len(data) - 1) * gap)) / 2
        for i, txt in enumerate(data):
            p = ease_back((lt - 0.25 - i * 0.5) / 0.45)
            if p <= 0: continue
            y = top + i * (bh + gap); x = x0 + (1 - min(1, p)) * 260
            t = strip_emoji(txt); size = 36
            while font(F_BOLD, size).getlength(t) > bw - 120 and size > 24: size -= 2
            f = font(F_BOLD, size); a = int(255 * min(1, p))
            rounded(d, (x, y, x1, y + bh), 34, (255, 255, 255, int(a * 0.96)))
            d.ellipse((x + 22, y + bh / 2 - 26, x + 74, y + bh / 2 + 26), fill=accent + (a,))
            d.text((x + 34, y + bh / 2 - 26), str(i + 1), font=font(F_HEAVY, 38), fill=(20, 20, 20, a))
            d.text((x + 92, y + bh / 2 - size * 0.68), t, font=f, fill=(20, 20, 24, a))
    elif kind == "number" and data:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 20
        p = ease_back(lt / 0.5)
        r = int(215 * (1 + 0.03 * math.sin(lt * 6)) * min(1, max(0.01, p)))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(0, 0, 0, 90), outline=accent + (230,), width=14)
        size = 210
        while font(F_HEAVY, size).getlength(data) > 380 and size > 80: size -= 8
        size = int(size * max(0.2, min(1.0, p)))
        f = font(F_HEAVY, size); tw = f.getlength(data)
        d.text((cx - tw / 2, cy - size * 0.66), data, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    elif kind == "vs" and data:
        ch, gap = 250, 40; top = y0 + (y1 - y0 - 2 * ch - gap) / 2
        for i, (title, sub) in enumerate(data):
            p = ease_back((lt - 0.25 - i * 0.9) / 0.45)
            if p <= 0: continue
            y = top + i * (ch + gap); x = x0 + (1 - min(1, p)) * 260; a = int(255 * min(1, p))
            good = len(title) > 0 and (title.lower() in ("healthy", "evergreen") or beat.get("good") == i)
            col = (46, 204, 113) if good else (255, 77, 77)
            rounded(d, (x, y, x1, y + ch), 34, (255, 255, 255, int(a * 0.96)))
            rounded(d, (x, y, x + 18, y + ch), 9, col + (a,))
            bx, by = x + 82, y + 72
            d.ellipse((bx - 42, by - 42, bx + 42, by + 42), fill=col + (a,))
            if good:
                d.line([(bx - 20, by + 2), (bx - 5, by + 18), (bx + 22, by - 16)], fill=(255, 255, 255, a), width=10, joint="curve")
            else:
                d.line([(bx - 17, by - 17), (bx + 17, by + 17)], fill=(255, 255, 255, a), width=10)
                d.line([(bx - 17, by + 17), (bx + 17, by - 17)], fill=(255, 255, 255, a), width=10)
            d.text((x + 142, y + 40), title.upper(), font=font(F_HEAVY, 50), fill=(20, 20, 24, a))
            lines = R.wrap(sub, F_BOLD, 34, x1 - x - 70)[:3]
            for j, l in enumerate(lines):
                d.text((x + 40, y + 132 + j * 42), l, font=font(F_BOLD, 34), fill=(70, 70, 80, a))


def draw_center_fx(d, beat, lt, accent, px):
    kind = beat["kind"]; cy = 1040
    if kind == "hook":
        for k in range(3):
            ph = ((lt * 0.9 + k / 3) % 1); r = 170 + ph * 420; a = int(150 * (1 - ph))
            d.ellipse((px - r, cy - r, px + r, cy + r), outline=accent + (a,), width=10)
    elif kind == "text":
        for k in range(6):
            ang = lt * 0.8 + k * math.pi / 3; rr = 360 + 20 * math.sin(lt * 2 + k)
            sx, sy = px + rr * math.cos(ang), cy - 40 + rr * 0.75 * math.sin(ang)
            s = 14 + 6 * math.sin(lt * 4 + k)
            d.polygon([(sx, sy - s * 2), (sx + s * 0.5, sy - s * 0.5), (sx + s * 2, sy), (sx + s * 0.5, sy + s * 0.5),
                       (sx, sy + s * 2), (sx - s * 0.5, sy + s * 0.5), (sx - s * 2, sy), (sx - s * 0.5, sy - s * 0.5)],
                      fill=accent + (200,) if k % 2 == 0 else (255, 255, 255, 170))
    elif kind == "cta":
        bounce = abs(math.sin(lt * 4.5)) * 44; x, y = 870, 1120 + bounce
        d.polygon([(x - 70, y), (x + 70, y), (x, y + 95)], fill=accent + (255,))
        rounded(d, (x - 26, y - 95, x + 26, y + 3), 12, accent + (255,))


def series_pill(s):
    f = font(F_HEAVY, 40); txt = f"{s['series']}  ·  EP {s['ep']}"
    tw = f.getlength(txt); w, h = int(tw + 120), 78
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    acc = R.hex2rgb(s["color"][0])
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=acc + (255,))
    # tiny Pip face badge
    d.ellipse((12, 10, 70, 68), fill=(255, 138, 61), outline=(22, 24, 46), width=3)
    for ex in (31, 51):
        d.ellipse((ex - 6, 30, ex + 6, 44), fill=(255, 255, 255)); d.ellipse((ex - 3, 34, ex + 3, 41), fill=(22, 24, 46))
    d.arc((30, 40, 52, 58), 20, 160, fill=(22, 24, 46), width=3)
    d.text((88, 12), txt, font=f, fill=(18, 18, 24, 255))
    return im


# ---------------------------------------------------------------- thumbnails
def thumbs(s, bg):
    acc, dark = R.hex2rgb(s["color"][0]), R.hex2rgb(s["color"][1])
    hook = s["beats"][0]["ost"]
    # vertical 1080x1920
    v = Image.fromarray(bg[200:200 + H]).convert("RGBA")
    d = ImageDraw.Draw(v)
    for k in range(3):
        r = 300 + k * 160; d.ellipse((540 - r, 1400 - r, 540 + r, 1400 + r), outline=acc + (110 - k * 30,), width=14)
    hi = R.headline_img(hook, acc, maxw=960, start=150, maxlines=3, minsize=90)
    v.alpha_composite(hi, (int(540 - hi.width / 2), 300))
    p, (ax, ay) = draw_pip(820, dict(pose=POSES["surprised"], expr=EXPR["surprised"], mouth=0.85, look=(0, -0.4)))
    v.alpha_composite(p, (int(540 - ax), int(1860 - ay)))
    pill = series_pill(s); v.alpha_composite(pill, (int(540 - pill.width / 2), 200))
    vp = f"{OUT}/{s['id']}_thumb_v.jpg"; v.convert("RGB").save(vp, quality=92)
    # landscape 1280x720
    L = Image.new("RGBA", (1280, 720), dark + (255,))
    L.alpha_composite(Image.fromarray(bg[400:400 + 720, :]).convert("RGBA").resize((1280, int(720 * 1280 / 1080))).crop((0, 0, 1280, 720)))
    d = ImageDraw.Draw(L)
    for k in range(3):
        r = 220 + k * 110; d.ellipse((1010 - r, 400 - r, 1010 + r, 400 + r), outline=acc + (120 - k * 35,), width=12)
    p, (ax, ay) = draw_pip(640, dict(pose=POSES["point_left"], expr=EXPR["surprised"], mouth=0.8, look=(-0.9, 0), point="L"))
    L.alpha_composite(p, (int(1020 - ax), int(712 - ay)))
    words = R.strip_emoji(hook); size = 104
    while True:
        lines = R.wrap(words, F_HEAVY, size, 700)
        if len(lines) <= 3 or size <= 60: break
        size -= 6
    f = font(F_HEAVY, size); lh = int(size * 1.1); y = 360 - lh * len(lines) / 2
    for i, l in enumerate(lines):
        col = acc if i == len(lines) - 1 else (255, 255, 255)
        d.text((56 + 5, y + 7), l, font=f, fill=(0, 0, 0, 160))
        d.text((56, y), l, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 255)); y += lh
    pill = series_pill(s).resize((int(series_pill(s).width * 0.7), int(78 * 0.7)), Image.LANCZOS)
    L.alpha_composite(pill, (56, 40))
    hp = f"{OUT}/{s['id']}_thumb_h.jpg"; L.convert("RGB").save(hp, quality=92)
    return vp, hp


# ---------------------------------------------------------------- main render
def render(s, stills=None):
    vid = s["id"]; apath = f"{AUD}/{vid}.mp3"
    is_loop = bool(s.get("seamless_loop"))
    adur = R.audio_duration(apath); total = adur + (0.04 if is_loop else 0.25)   # ultra-tight 40ms seam in 1M loop mode!
    accent = R.hex2rgb(s["color"][0]); dark = R.hex2rgb(s["color"][1])
    beats = s["beats"]; bt = R.beat_times(s, adur)
    heads = [R.headline_img(b["ost"], accent, maxw=960, start=124, maxlines=3, minsize=68) for b in beats]
    caps = []
    for b, (t0, t1) in zip(beats, bt):
        caps.extend(R.chunk_words(R.word_times(b["vo"], t0, t1)))
    seed = sum(ord(c) for c in vid)
    bg = R.make_bg(accent, dark, seed)
    env = mouth_envelope(decode_mono(apath), 16000, FPS)
    segs = segments_for(beats, bt)
    anim = PipAnimator(env, FPS, segs, seed=seed)
    pill = series_pill(s)
    capf = font(F_HEAVY, 84)
    if stills is None:
        thumbs(s, bg)

    def frame(t):
        bi = next((i for i, (a, b) in enumerate(bt) if a <= t < b), len(beats) - 1)
        t0, t1 = bt[bi]; lt = t - t0; beat = beats[bi]
        bg_phase = (2 * math.pi * t / max(1.0, total)) if is_loop else (t * 0.25)
        off = int(200 + 180 * math.sin(bg_phase))
        fr = Image.fromarray(bg[off:off + H]).convert("RGBA")
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        layer.alpha_composite(pill, (int(W / 2 - pill.width / 2), 196))
        # Pip placement (eases between center and side)
        mode = "side" if beat["kind"] in BOARD_KINDS else "center"
        pm = ("side" if beats[bi - 1]["kind"] in BOARD_KINDS else "center") if bi > 0 else mode
        k = ease_out(lt / 0.35) if bi > 0 else 1.0
        px = MODES[pm][0] + (MODES[mode][0] - MODES[pm][0]) * k
        ph = MODES[pm][1] + (MODES[mode][1] - MODES[pm][1]) * k
        if mode == "center": draw_center_fx(d, beat, lt, accent, px)
        if beat["kind"] in BOARD_KINDS: draw_board(layer, d, beat, lt, accent)
        st = anim.state(t)
        sp, (ax, ay) = draw_pip(int(ph), st)
        layer.alpha_composite(sp, (int(px - ax), int(FEET_Y - ay)))
        # headline: frame 1 already readable for the hook, pop-in for later beats
        hi = heads[bi]
        sc = (0.94 + 0.06 * ease_out(lt / 0.2)) if bi == 0 else (0.6 + 0.4 * ease_back(lt / 0.3))
        sc *= (1 + 0.01 * lt) * min(1.0, 360 / hi.height)   # never overlap Pip's head
        if lt > 3.0 and (lt % 3.0) < 0.12: sc *= 1.035
        hw, hh = max(1, int(hi.width * sc)), max(1, int(hi.height * sc))
        hs = hi.resize((hw, hh), Image.BILINEAR)
        layer.alpha_composite(hs, (int(W / 2 - hw / 2), int(300 + (min(hi.height, 360) - hh) / 2)))
        # karaoke captions
        ch = next((c for c in caps if c[0][1] <= t < c[-1][2] + 0.08), None)
        if ch and t < adur:
            words = [strip_emoji(w[0]).upper() for w in ch]
            cf = capf; sp_ = cf.getlength(" "); widths = [cf.getlength(w) for w in words]
            totw = sum(widths) + sp_ * (len(words) - 1)
            if totw > 940:
                cf = font(F_HEAVY, int(84 * 940 / totw)); sp_ = cf.getlength(" "); widths = [cf.getlength(w) for w in words]
                totw = sum(widths) + sp_ * (len(words) - 1)
            x = W / 2 - totw / 2; y = 1415 + (1 - ease_back((t - ch[0][1]) / 0.15)) * 30
            for (w, a, b), txt, wd in zip(ch, words, widths):
                col = (255, 225, 77) if a <= t < b + 0.05 else (255, 255, 255)
                d.text((x, y), txt, font=cf, fill=col + (255,), stroke_width=8, stroke_fill=(0, 0, 0, 255)); x += wd + sp_
        fr.alpha_composite(layer)
        if 0 < lt < 0.06 and bi > 0:
            fr = Image.blend(fr, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.25 * (1 - lt / 0.06))
        return fr.convert("RGB")

    if stills is not None:
        for t in stills:
            frame(t).save(f"{OUT}/{vid}_still_{t:05.2f}.jpg", quality=85)
        print("stills", vid, [round(a, 2) for a, _ in bt], round(total, 2)); return

    # Build clean 48kHz stereo voiceover + synchronized action SFX mix
    vo_raw = subprocess.run(
        [FF, "-v", "quiet", "-i", apath, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-f", "s16le", "-ac", "2", "-ar", "48000", "-"],
        capture_output=True
    ).stdout
    vo_st = np.frombuffer(vo_raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768.0
    tot_samples = int(total * 48000)
    base_st = np.zeros((tot_samples, 2), np.float32)
    ncopy = min(tot_samples, len(vo_st))
    base_st[:ncopy] = vo_st[:ncopy]
    sfx_events = SFX.events_for_short(beats, bt, segs)
    if is_loop:
        sfx_events.append((max(0.0, total - 0.14), "whoosh", 0.90, 0.0))
    mixed_st = SFX.mix_events(base_st, sfx_events)
    wav_tmp = f"/var/tmp/{vid}_mix.wav"
    pcm16 = (np.clip(mixed_st, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(wav_tmp, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(48000); wf.writeframes(pcm16.tobytes())

    out = f"{OUT}/{vid}.mp4"
    # Spool discrete JPEG frames before encoding. This is slightly more I/O than
    # a rawvideo pipe, but avoids partial-frame/pipe corruption on long renders.
    import tempfile, shutil
    frame_dir = tempfile.mkdtemp(prefix=f"{vid}_frames_")
    nf = int(total * FPS)
    try:
        for fi in range(nf):
            rgb = frame(fi / FPS)
            if fi == int(1.2 * FPS): rgb.save(f"{OUT}/{vid}_cover.jpg", quality=90)
            rgb.save(os.path.join(frame_dir, f"frame_{fi:06d}.jpg"), format="JPEG", quality=92, subsampling=0)
        cmd = [FF, "-y", "-loglevel", "error", "-framerate", str(FPS), "-start_number", "0",
               "-i", os.path.join(frame_dir, "frame_%06d.jpg"), "-i", wav_tmp,
               "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-preset", "veryfast",
               "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-threads", "2",
               "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.2f}",
               "-vf", f"drawbox=x=0:y=ih-10:w=iw*t/{total:.2f}:h=10:color=white@0.85:t=fill", "-movflags", "+faststart", out]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(f"FFmpeg encode failed ({result.returncode}): {result.stderr[-3000:]}")
    finally:
        shutil.rmtree(frame_dir, ignore_errors=True)
        if os.path.exists(wav_tmp): os.remove(wav_tmp)
    # Verify the container/streams before treating a render as complete.
    probe = subprocess.run([FF, "-v", "error", "-i", out, "-f", "null", "-"], capture_output=True, text=True)
    if probe.returncode:
        raise RuntimeError(f"Rendered MP4 failed decode validation: {probe.stderr[-3000:]}")
    json.dump({"id": vid, "duration": round(total, 2), "mascot": "Pip", "series": s["series"], "ep": s["ep"],
               "sfx_events": len(sfx_events),
               "beats": [[round(a, 2), round(b, 2)] for a, b in bt]}, open(f"{OUT}/{vid}.json", "w"))
    print(vid, "done", round(total, 1), "s | sfx:", len(sfx_events), "|", os.path.getsize(out) // 1024, "KB", flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    stills = None
    if "--stills" in sys.argv:
        stills = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
        args = [a for a in args if a != sys.argv[sys.argv.index("--stills") + 1]]
    for s in SCRIPTS:
        if s["id"] in args: render(s, stills)

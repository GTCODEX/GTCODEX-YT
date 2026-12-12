#!/usr/bin/env python3
"""ChannelOps Shorts renderer: script + voiceover -> 1080x1920 motion-graphics MP4.
Usage: python3 render.py SH-001 [SH-002 ...]   (or no args for all)"""
import sys, os, re, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.expanduser("~/channelops/scripts"))
from scripts import SCRIPTS

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1080, 1920, 30
ROOT = os.path.expanduser("~/channelops")
AUD, OUT = f"{ROOT}/audio", f"{ROOT}/videos"
os.makedirs(OUT, exist_ok=True)

def pick_font(cands):
    for c in cands:
        if os.path.exists(c): return c
    raise SystemExit("no font")
F_HEAVY = pick_font(["/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",
                     "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"])
F_BOLD = pick_font(["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"])
_fc = {}
def font(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

def hex2rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def strip_emoji(s): return re.sub(r"[\U00010000-\U0010FFFF\u2600-\u27BF\uFE0F]", "", s).strip()
def ease_out(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def ease_back(t):
    t = max(0, min(1, t)); c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------- timing ----------
def audio_duration(path):
    out = subprocess.run([FF, "-i", path], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)

def silences(path):
    out = subprocess.run([FF, "-i", path, "-af", "silencedetect=noise=-32dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [((a + b) / 2) for a, b in zip(st, en)]

def weight(text):
    return len(text) + 6 * len(re.findall(r"[.,?!:]", text))

def beat_times(s, dur):
    beats = s["beats"]; ws = [weight(b["vo"]) for b in beats]; tot = sum(ws)
    sil = silences(f"{AUD}/{s['id']}.mp3")
    bounds, acc = [0.0], 0
    for w in ws[:-1]:
        acc += w; est = dur * acc / tot
        near = [x for x in sil if abs(x - est) < 1.6 and x > bounds[-1] + 1.0]
        bounds.append(min(near, key=lambda x: abs(x - est)) if near else est)
    bounds.append(dur)
    return list(zip(bounds[:-1], bounds[1:]))

def word_times(vo, t0, t1):
    words = vo.split(); ws = [weight(w) + 2 for w in words]; tot = sum(ws)
    span = (t1 - t0) - 0.15; out, acc = [], t0
    for w, k in zip(words, ws):
        d = span * k / tot; out.append((w, acc, acc + d)); acc += d
    return out

def chunk_words(wt, maxn=3):
    chunks, cur = [], []
    for item in wt:
        cur.append(item)
        if len(cur) >= maxn or re.search(r"[.,?!:]$", item[0]):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    return chunks

# ---------- drawing helpers ----------
def wrap(text, fpath, size, maxw):
    f = font(fpath, size); words = text.split(); lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def headline_img(text, accent, maxw=960, start=132, maxlines=3, minsize=70):
    text = strip_emoji(text); size = start
    while True:
        lines = wrap(text, F_HEAVY, size, maxw)
        if (len(lines) <= maxlines and all(font(F_HEAVY, size).getlength(l) <= maxw for l in lines)) or size <= minsize: break
        size -= 6
    f = font(F_HEAVY, size); lh = int(size * 1.12); pad = 30
    img = Image.new("RGBA", (maxw + 2 * pad, lh * len(lines) + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # highlight last line in accent for emphasis
    for i, l in enumerate(lines):
        x = (img.width - f.getlength(l)) / 2; y = pad + i * lh
        col = accent if (i == len(lines) - 1 and len(lines) > 1) else (255, 255, 255)
        d.text((x + 6, y + 8), l, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), l, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return img

def make_bg(c1, c2, seed):
    rng = np.random.default_rng(seed)
    hh = H + 400
    y = np.linspace(0, 1, hh)[:, None]
    a, b = np.array(c2, float), np.array(c1, float) * 0.14 + np.array(c2, float) * 0.86
    base = a[None, None, :] * (1 - y[..., None]) + b[None, None, :] * y[..., None]
    base = np.repeat(base, W, axis=1)
    yy, xx = np.mgrid[0:hh, 0:W]
    for _ in range(3):
        cx, cy, r = rng.uniform(0, W), rng.uniform(0, hh), rng.uniform(380, 700)
        g = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
        base = base + g * np.array(c1, float) * 0.16
    # subtle diagonal lines texture
    lines = ((xx + yy) % 90 < 2)[..., None] * 8.0
    base = base + lines
    noise = rng.normal(0, 4, (hh, W, 1))
    return np.clip(base + noise, 0, 255).astype(np.uint8)

def rounded(d, box, r, fill, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

# ---------- per-beat visuals ----------
def draw_visual(img, d, beat, lt, dur, accent, seed):
    kind, data = beat["kind"], beat.get("data")
    cy = 1060
    if kind == "bars" and data:
        n = len(data); bh = 92; gap = 46; top = cy - (n * bh + (n - 1) * gap) / 2
        mx = max(v for _, v in data)
        for i, (lab, v) in enumerate(data):
            p = ease_out((lt - 0.35 - i * 0.35) / 0.9)
            y = top + i * (bh + gap)
            lf = font(F_BOLD, 44)
            d.text((90, y - 54), lab.upper(), font=lf, fill=(255, 255, 255, 230))
            rounded(d, (90, y, 990, y + bh), 22, (255, 255, 255, 38))
            wv = 900 * v * p
            if wv > 44:
                col = accent if v == mx else (235, 235, 235)
                rounded(d, (90, y, 90 + wv, y + bh), 22, col + (255,))
    elif kind == "bubbles" and data:
        for i, txt in enumerate(data):
            p = ease_back((lt - 0.3 - i * 0.55) / 0.45)
            if p <= 0: continue
            y = 820 + i * 135; x = 110 + (i % 2) * 60 - (1 - p) * 300
            f = font(F_BOLD, 40); tw = f.getlength(strip_emoji(txt))
            a = int(255 * min(1, p))
            rounded(d, (x, y, x + tw + 150, y + 112), 34, (255, 255, 255, int(a * 0.95)))
            d.ellipse((x + 22, y + 26, x + 82, y + 86), fill=accent + (a,))
            d.text((x + 102, y + 30), strip_emoji(txt), font=f, fill=(20, 20, 20, a))
    elif kind == "number" and data:
        p = ease_back(lt / 0.5)
        size = int(330 * max(0.2, p))
        f = font(F_HEAVY, size); tw = f.getlength(data)
        pulse = 1 + 0.03 * math.sin(lt * 6)
        r = int(300 * pulse * min(1, p))
        d.ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), outline=accent + (200,), width=12)
        d.text((W / 2 - tw / 2, cy - size * 0.62), data, font=f, fill=(255, 255, 255, 255),
               stroke_width=6, stroke_fill=(0, 0, 0, 255))
    elif kind == "cta":
        bounce = abs(math.sin(lt * 4.5)) * 50
        x, y = W / 2, 1000 + bounce
        d.polygon([(x - 110, y), (x + 110, y), (x, y + 140)], fill=accent + (255,))
        rounded(d, (x - 40, y - 140, x + 40, y + 4), 14, accent + (255,))
    elif kind == "hook":
        # expanding rings
        for k in range(3):
            ph = ((lt * 0.9 + k / 3) % 1)
            r = 120 + ph * 420; a = int(160 * (1 - ph))
            d.ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), outline=accent + (a,), width=10)
        f = font(F_HEAVY, 200); q = "?" if "?" in beat["vo"][:120] else "!"
        tw = f.getlength(q); s = 1 + 0.06 * math.sin(lt * 8)
        d.text((W / 2 - tw / 2, cy - 130), q, font=f, fill=accent + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    else:  # text: animated accent underline + side tick marks (changes keep attention)
        p = ease_out((lt - 0.2) / 0.6)
        wv = 700 * p
        rounded(d, (W / 2 - wv / 2, cy - 14, W / 2 + wv / 2, cy + 14), 14, accent + (255,))
        for k in range(5):
            pk = ease_out((lt - 0.5 - k * 0.12) / 0.4)
            if pk <= 0: continue
            xk = W / 2 - 260 + k * 130
            d.ellipse((xk - 14 * pk, cy + 90 - 14 * pk, xk + 14 * pk, cy + 90 + 14 * pk), fill=(255, 255, 255, int(200 * pk)))

# ---------- main render ----------
def render(s):
    vid = s["id"]; apath = f"{AUD}/{vid}.mp3"
    adur = audio_duration(apath); total = adur + 0.6
    accent = hex2rgb(s["color"][0]); dark = hex2rgb(s["color"][1])
    beats = s["beats"]; bt = beat_times(s, adur)
    heads = [headline_img(b["ost"], accent, start=150 if b["kind"] in ("hook", "text", "cta") else 120) for b in beats]
    caps = []
    for b, (t0, t1) in zip(beats, bt):
        caps.extend(chunk_words(word_times(b["vo"], t0, t1)))
    bg = make_bg(accent, dark, hash(vid) % 1000)
    nf = int(total * FPS)
    out = f"{OUT}/{vid}.mp4"
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", apath, "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]", "-map", "0:v", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.2f}", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    capf = font(F_HEAVY, 84); tagf = font(F_BOLD, 36)
    for fi in range(nf):
        t = fi / FPS
        bi = next((i for i, (a, b) in enumerate(bt) if a <= t < b), len(beats) - 1)
        t0, t1 = bt[bi]; lt = t - t0; beat = beats[bi]
        off = int(200 + 180 * math.sin(t * 0.25))
        frame = Image.fromarray(bg[off:off + H]).convert("RGBA")
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        # top progress bar + tag
        rounded(d, (60, 70, W - 60, 82), 6, (255, 255, 255, 60))
        rounded(d, (60, 70, 60 + (W - 120) * min(1, t / total), 82), 6, accent + (255,))
        tag = f"{vid}  ·  CHANNELOPS"
        tw = tagf.getlength(tag)
        rounded(d, (W / 2 - tw / 2 - 28, 230, W / 2 + tw / 2 + 28, 296), 33, (0, 0, 0, 140))
        d.text((W / 2 - tw / 2, 238), tag, font=tagf, fill=(255, 255, 255, 230))
        # visual
        draw_visual(layer, d, beat, lt, t1 - t0, accent, fi)
        # headline with pop-in + slow push + punch every 3s
        hi = heads[bi]
        sc = (0.55 + 0.45 * ease_back(lt / 0.32)) * (1 + 0.012 * lt)
        if lt > 3.0 and (lt % 3.0) < 0.12: sc *= 1.04
        hw, hh = max(1, int(hi.width * sc)), max(1, int(hi.height * sc))
        hs = hi.resize((hw, hh), Image.BILINEAR)
        hy = int(560 - hh / 2) if beat["kind"] not in ("number",) else int(500 - hh / 2)
        layer.alpha_composite(hs, (int(W / 2 - hw / 2), max(320, hy)))
        # captions (karaoke)
        ch = next((c for c in caps if c[0][1] <= t < c[-1][2] + 0.08), None)
        if ch and t < adur:
            words = [strip_emoji(w[0]).upper() for w in ch]
            sp = capf.getlength(" ")
            widths = [capf.getlength(w) for w in words]
            totw = sum(widths) + sp * (len(words) - 1)
            scale = min(1.0, 960 / max(1, totw))
            cf = font(F_HEAVY, int(84 * scale)) if scale < 1 else capf
            widths = [cf.getlength(w) for w in words]; sp = cf.getlength(" ")
            totw = sum(widths) + sp * (len(words) - 1)
            x = W / 2 - totw / 2; y = 1400
            pop = ease_back((t - ch[0][1]) / 0.15)
            y += (1 - pop) * 30
            for (w, a, b), txt, wd in zip(ch, words, widths):
                active = a <= t < b + 0.05
                col = (255, 225, 77) if active else (255, 255, 255)
                d.text((x, y), txt, font=cf, fill=col + (255,), stroke_width=8, stroke_fill=(0, 0, 0, 255))
                x += wd + sp
        frame.alpha_composite(layer)
        # beat transition flash
        if lt < 0.08 and bi > 0:
            frame = Image.blend(frame, Image.new("RGBA", (W, H), (255, 255, 255, 255)), 0.35 * (1 - lt / 0.08))
        rgb = frame.convert("RGB")
        if fi == int(1.2 * FPS): rgb.save(f"{OUT}/{vid}_cover.jpg", quality=90)
        proc.stdin.write(rgb.tobytes())
    proc.stdin.close(); proc.wait()
    json.dump({"id": vid, "duration": round(total, 2), "beats": [[round(a, 2), round(b, 2)] for a, b in bt]},
              open(f"{OUT}/{vid}.json", "w"))
    print(vid, "done", round(total, 1), "s", os.path.getsize(out) // 1024, "KB", flush=True)

if __name__ == "__main__":
    ids = sys.argv[1:] or [s["id"] for s in SCRIPTS]
    for s in SCRIPTS:
        if s["id"] in ids: render(s)

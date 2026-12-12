"""Pip - the ChannelOps mascot.

A flat-cartoon character drawn procedurally with PIL so it can be fully animated
(lip-sync from the voiceover, blinking, eye direction, eyebrows, arm poses, bounce).

    img, (ax, ay) = draw_pip(height_px, state)   # RGBA sprite + feet anchor inside it
    anim = PipAnimator(env, fps, segments)        # per-frame state from a pose schedule
    env = mouth_envelope(mono_float_pcm, sr, fps) # 0..1 mouth openness per frame
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw

OUT = (22, 24, 46)
COL = dict(head=(255, 138, 61), head_hi=(255, 170, 105), cheek=(255, 112, 112), hood=(46, 196, 182),
           hood_d=(28, 150, 140), leg=(38, 42, 82), shoe=(250, 250, 250), white=(255, 255, 255),
           band=(38, 42, 82), cup=(255, 79, 163), cup_d=(214, 52, 130), mouth=(110, 18, 40), tongue=(255, 112, 135))

# pose = (L shoulder, L elbow, R shoulder, R elbow, head tilt deg, body lean)
# angles in degrees: 0 = arm straight down, 90 = horizontal outward, 180 = straight up.
# "L" is the arm on the LEFT of the screen.
POSES = {
    "idle":        (14, 10, 14, 10, 0, 0),
    "talk":        (32, 60, 28, 78, 0, 0),
    "wave":        (14, 10, 120, 40, 5, 0),
    "point_up":    (14, 10, 135, 25, -5, 0),
    "point_left":  (95, 0, 16, 12, -4, -1),
    "point_right": (16, 12, 95, 0, 4, 1),
    "point_down":  (34, -8, 16, 12, 7, 0),
    "shrug":       (42, 74, 42, 74, 9, 0),
    "think":       (24, 36, 95, 132, -9, 0),
    "excited":     (128, 22, 128, 22, 0, 0),
    "surprised":   (78, 46, 78, 46, 0, 0),
    "present":     (62, 52, 14, 10, 3, 0),
    "count":       (14, 10, 118, 52, 3, 0),
}
# expression = (brow raise -1..1, brow angry 0..1, smile 0..1, eye scale)
EXPR = {
    "idle": (0.15, 0, 0.8, 1.0), "talk": (0.2, 0, 0.7, 1.0), "wave": (0.45, 0, 1.0, 1.0),
    "point_up": (0.35, 0, 0.7, 1.0), "point_left": (0.3, 0, 0.7, 1.0), "point_right": (0.3, 0, 0.7, 1.0),
    "point_down": (0.4, 0, 0.9, 1.0), "shrug": (0.85, 0, 0.3, 1.0), "think": (-0.1, 0.35, 0.2, 0.92),
    "excited": (0.9, 0, 1.0, 1.12), "surprised": (1.0, 0, 0.0, 1.2), "present": (0.3, 0, 0.8, 1.0),
    "count": (0.35, 0, 0.7, 1.0),
}
POINTS = {"point_up": "R", "point_right": "R", "point_left": "L", "point_down": "L", "count": "R"}


def _lerp(a, b, t): return a + (b - a) * t
def _ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def draw_pip(hpx, st=None, ss=2):
    """Return (RGBA sprite, (anchor_x, anchor_y)) for a Pip of total height ~hpx (feet anchor)."""
    st = st or {}
    pose = st.get("pose", POSES["idle"]); la1, la2, ra1, ra2, tilt, lean = pose
    raise_, angry, smile, escale = st.get("expr", EXPR["idle"])
    mouth = st.get("mouth", 0.0); blink = st.get("blink", 0.0)
    lx, ly = st.get("look", (0.0, 0.0)); bob = st.get("bob", 0.0); point = st.get("point")
    U = hpx * ss
    cw, ch = int(1.05 * U), int(1.14 * U)
    fx, fy = cw / 2, 1.08 * U
    img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    ow = max(2, int(0.014 * U))
    by = bob * U

    def P(x, y, b=True): return (fx + x * U, fy + y * U + (by if b else 0))

    def seg(p, q, w, fill):
        for col, ww in ((OUT, w + 2 * ow), (fill, w)):
            d.line([p, q], fill=col, width=int(ww))
            for c in (p, q): d.ellipse((c[0] - ww / 2, c[1] - ww / 2, c[0] + ww / 2, c[1] + ww / 2), fill=col)

    # shadow
    sx, sy = P(0, 0, False)
    d.ellipse((sx - 0.2 * U, sy - 0.03 * U, sx + 0.2 * U, sy + 0.03 * U), fill=(0, 0, 0, 90))
    # legs + shoes (feet stay planted, hips bob)
    for s in (-1, 1):
        hip = P(s * 0.06 + lean * 0.01, -0.22); foot = P(s * 0.075, -0.04, False)
        foot = (foot[0], foot[1] + min(0, by) * 0.0)
        seg(hip, foot, 0.06 * U, COL["leg"])
        cx, cy = foot[0] + s * 0.03 * U, foot[1] + 0.012 * U
        d.ellipse((cx - 0.068 * U, cy - 0.036 * U, cx + 0.068 * U, cy + 0.036 * U), fill=COL["shoe"], outline=OUT, width=ow)
    # torso (hoodie)
    tx = lean * 0.015
    d.rounded_rectangle((*P(-0.14 + tx, -0.505), *P(0.14 + tx, -0.19)), int(0.075 * U), fill=COL["hood"], outline=OUT, width=ow)
    d.rounded_rectangle((*P(-0.075 + tx, -0.315), *P(0.075 + tx, -0.245)), int(0.02 * U), outline=COL["hood_d"], width=max(2, ow // 1))
    for s in (-1, 1):
        d.line([P(s * 0.03 + tx, -0.47), P(s * 0.035 + tx, -0.40)], fill=COL["white"], width=max(2, int(0.012 * U)))
    # ---- head on its own layer (for tilt) ----
    HS = int(0.66 * U); hc = HS / 2
    hl = Image.new("RGBA", (HS, HS), (0, 0, 0, 0)); h = ImageDraw.Draw(hl)

    def Q(x, y): return (hc + x * U, hc + y * U)
    R = 0.235
    # tuft (signature curl)
    h.line([Q(0.0, -R + 0.01), Q(0.02, -R - 0.05), Q(0.06, -R - 0.06)], fill=OUT, width=int(0.03 * U), joint="curve")
    h.line([Q(0.0, -R + 0.01), Q(0.02, -R - 0.05), Q(0.06, -R - 0.06)], fill=COL["head"], width=int(0.014 * U), joint="curve")
    # head
    h.ellipse((*Q(-R, -R), *Q(R, R)), fill=COL["head"], outline=OUT, width=ow)
    h.ellipse((*Q(-R * 0.62, -R * 0.86), *Q(-R * 0.18, -R * 0.55)), fill=COL["head_hi"])
    # headphone band + cups
    bb = R + 0.035
    h.arc((*Q(-bb, -bb), *Q(bb, bb)), 198, 342, fill=OUT, width=int(0.05 * U))
    h.arc((*Q(-bb, -bb), *Q(bb, bb)), 199, 341, fill=COL["band"], width=int(0.028 * U))
    for s in (-1, 1):
        x0 = s * (R + 0.005)
        h.rounded_rectangle((*Q(x0 - 0.042, -0.075), *Q(x0 + 0.042, 0.075)), int(0.03 * U), fill=COL["cup"], outline=OUT, width=ow)
        h.rounded_rectangle((*Q(x0 - 0.02 + s * 0.012, -0.045), *Q(x0 + 0.02 + s * 0.012, 0.045)), int(0.015 * U), fill=COL["cup_d"])
    # cheeks
    for s in (-1, 1):
        h.ellipse((*Q(s * 0.135 - 0.04, 0.055), *Q(s * 0.135 + 0.04, 0.09)), fill=COL["cheek"])
    # eyes
    ex, ey, rx, ry = 0.078, -0.035, 0.056 * escale, 0.07 * escale
    for s in (-1, 1):
        cx = s * ex
        oy = ry * max(0.08, 1 - blink)
        if blink > 0.85:
            h.line([Q(cx - rx, ey), Q(cx + rx, ey)], fill=OUT, width=int(0.016 * U))
        else:
            h.ellipse((*Q(cx - rx, ey - oy), *Q(cx + rx, ey + oy)), fill=COL["white"], outline=OUT, width=ow)
            if blink < 0.55:
                px, py = cx + lx * 0.022, ey + ly * 0.026
                pr = 0.031
                h.ellipse((*Q(px - pr, py - pr), *Q(px + pr, py + pr)), fill=OUT)
                h.ellipse((*Q(px + 0.006, py - 0.019), *Q(px + 0.018, py - 0.007)), fill=COL["white"])
        # brows
        by0 = ey - ry - 0.035 - 0.03 * raise_
        inner, outer = cx - s * 0.038, cx + s * 0.05
        h.line([Q(inner, by0 + 0.022 * angry), Q(outer, by0 - 0.006 * (1 - angry))], fill=OUT, width=int(0.022 * U))
    # mouth
    mx, my = 0.0, 0.1
    if mouth < 0.08:
        w = 0.05 + 0.02 * smile; dd = 0.012 + 0.035 * smile
        if smile < 0.15:
            h.line([Q(mx - 0.035, my + 0.01), Q(mx + 0.035, my + 0.01)], fill=OUT, width=int(0.016 * U))
        else:
            h.arc((*Q(mx - w, my - dd), *Q(mx + w, my + dd)), 15, 165, fill=OUT, width=int(0.017 * U))
    else:
        w = 0.042 + 0.022 * mouth * (0.6 + 0.4 * smile); hgt = 0.02 + 0.07 * mouth
        if smile < 0.05: w = hgt * 0.7 + 0.02  # "O"
        h.ellipse((*Q(mx - w, my - hgt * 0.45), *Q(mx + w, my + hgt * 0.55)), fill=COL["mouth"], outline=OUT, width=ow)
        if hgt > 0.04:
            h.chord((*Q(mx - w * 0.6, my + hgt * 0.05), *Q(mx + w * 0.6, my + hgt * 0.5)), 0, 180, fill=COL["tongue"])
    if abs(tilt) > 0.3:
        hl = hl.rotate(-tilt, resample=Image.BICUBIC, center=(hc, hc + 0.2 * U))
    hx, hy = P(lean * 0.03, -0.72)
    img.alpha_composite(hl, (int(hx - hc), int(hy - hc)))
    # arms
    hands = {}
    for side, a1, a2 in (("L", la1, la2), ("R", ra1, ra2)):
        s = -1 if side == "L" else 1
        sh = (s * 0.125 + tx, -0.455)
        r1, r2 = math.radians(a1), math.radians(a1 + a2)
        el = (sh[0] + 0.135 * s * math.sin(r1), sh[1] + 0.135 * math.cos(r1))
        ha = (el[0] + 0.125 * s * math.sin(r2), el[1] + 0.125 * math.cos(r2))
        seg(P(*sh), P(*el), 0.052 * U, COL["hood"]); seg(P(*el), P(*ha), 0.05 * U, COL["hood"])
        hands[side] = (ha, (s * math.sin(r2), math.cos(r2)))
    for side, (ha, dv) in hands.items():
        if point == side:
            tip = (ha[0] + dv[0] * 0.06, ha[1] + dv[1] * 0.06)
            seg(P(*ha), P(*tip), 0.022 * U, COL["head"])
        hx, hy = P(*ha); r = 0.036 * U
        d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=COL["head"], outline=OUT, width=ow)


    out = img.resize((cw // ss, ch // ss), Image.LANCZOS)
    return out, (fx / ss, fy / ss)


def mouth_envelope(pcm, sr, fps):
    """pcm: mono float array. Returns per-frame mouth openness 0..1 (quantised, cartoon-style)."""
    hop = sr / fps; n = int(len(pcm) / hop) + 1
    rms = np.zeros(n)
    for i in range(n):
        a = pcm[int(i * hop):int((i + 1) * hop)]
        rms[i] = float(np.sqrt(np.mean(a * a))) if len(a) else 0.0
    ref = np.percentile(rms[rms > 1e-4], 92) if np.any(rms > 1e-4) else 1.0
    x = np.clip(rms / max(ref, 1e-6), 0, 1.2)
    out = np.zeros(n); v = 0.0
    for i in range(n):
        v = v + (x[i] - v) * (0.75 if x[i] > v else 0.35)
        out[i] = v
    q = np.where(out < 0.12, 0, np.where(out < 0.35, 0.35, np.where(out < 0.65, 0.7, 1.0)))
    return q


class PipAnimator:
    """segments: list of dict(t0, t1, pose, look=(x,y) default, look_first=(x,y)|None)."""

    def __init__(self, env, fps, segments, seed=7, blend=0.32, wave_speed=9.0):
        self.env, self.fps, self.seg, self.blend = env, fps, segments, blend
        rnd = random.Random(seed); t = 1.2; self.blinks = []
        end = segments[-1]["t1"] + 5 if segments else 60
        while t < end:
            self.blinks.append(t); t += rnd.uniform(2.2, 4.6)
        self.wave_speed = wave_speed

    def _seg(self, t):
        for i, s in enumerate(self.seg):
            if s["t0"] <= t < s["t1"]: return i
        return len(self.seg) - 1

    def state(self, t):
        i = self._seg(t); s = self.seg[i]
        prev = self.seg[i - 1]["pose"] if i > 0 else s["pose"]
        k = _ease((t - s["t0"]) / self.blend) if i > 0 else 1.0
        A, B = POSES[prev], POSES[s["pose"]]
        pose = [_lerp(a, b, k) for a, b in zip(A, B)]
        EA, EB = EXPR[prev], EXPR[s["pose"]]
        expr = [_lerp(a, b, k) for a, b in zip(EA, EB)]
        fi = min(len(self.env) - 1, int(t * self.fps)) if len(self.env) else 0
        m = float(self.env[fi]) if len(self.env) else 0.0
        speaking = m > 0
        # gesture life
        if s["pose"] == "talk":
            pose[1] += 16 * math.sin(t * 3.3) * (0.4 + 0.6 * speaking)
            pose[3] += 20 * math.sin(t * 2.7 + 1.3) * (0.4 + 0.6 * speaking)
            pose[0] += 6 * math.sin(t * 1.9)
        elif s["pose"] == "wave":
            pose[3] += 26 * math.sin(t * self.wave_speed)
        elif s["pose"] == "excited":
            pose[0] += 8 * math.sin(t * 7); pose[2] += 8 * math.sin(t * 7 + 1.5)
        elif s["pose"] == "count":
            pose[3] += 10 * math.sin(t * 4)
        pose[4] += 2.2 * math.sin(t * 1.3)  # gentle head sway
        bob = -0.006 * (0.5 + 0.5 * math.sin(t * 2.4)) - 0.012 * m
        if s["pose"] == "excited": bob -= 0.025 * abs(math.sin(t * 6))
        # blink
        blink = 0.0
        for b in self.blinks:
            if b <= t < b + 0.16: blink = 1 - abs((t - b) / 0.08 - 1); break
        # eyes
        lf = s.get("look_first"); look = s.get("look", (0.0, 0.0))
        lt = t - s["t0"]
        if lf is not None and lt < 0.7: look = lf
        look = (look[0] + 0.15 * math.sin(t * 0.9), look[1] + 0.1 * math.sin(t * 1.1))
        return dict(pose=tuple(pose), expr=tuple(expr), mouth=m, blink=blink, look=look, bob=bob,
                    point=POINTS.get(s["pose"]) if k > 0.6 else POINTS.get(prev))

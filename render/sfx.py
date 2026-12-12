"""ChannelOps Procedural Action Sound-Effects Engine (sfx.py).
Synthesizes crisp, broadcast-clean stereo 48kHz foley & UI sound effects synchronized to
every visual action and Pip pose transition in Shorts (render_pip.py) and Long-form (render_lf.py).

All sounds are band-limited, click-free, and subtly ducked (-14 dB to -20 dB below voiceover)
so they make every cut, card pop, bar rise, number slam, and Pip gesture feel tactile without
ever competing with speech intelligibility.
"""
import math
import numpy as np

SR = 48000
_CACHE = {}


def _env(n, attack_s=0.004, decay_rate=12.0):
    t = np.arange(n, dtype=np.float32) / SR
    att = np.clip(t / max(1e-4, attack_s), 0.0, 1.0)
    dec = np.exp(-t * decay_rate)
    # tiny tail fade to guarantee zero DC/click
    fade = min(n // 4, int(0.008 * SR))
    if fade > 1:
        dec[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return att * dec


def _stereo(mono, pan=0.0, width=0.0004):
    """Convert 1D mono array to (N, 2) stereo with pan (-1 left .. +1 right) and micro Haas width."""
    l_gain = math.cos((pan + 1.0) * math.pi / 4.0)
    r_gain = math.sin((pan + 1.0) * math.pi / 4.0)
    shift = int(abs(width) * SR)
    left = mono * l_gain
    right = np.roll(mono, shift) * r_gain if shift > 0 else mono * r_gain
    if shift > 0:
        right[:shift] = 0.0
    return np.stack([left, right], axis=1).astype(np.float32)


def synth(kind, vol=1.0, pan=0.0):
    key = (kind, round(vol, 3), round(pan, 2))
    if key in _CACHE:
        return _CACHE[key]

    rng = np.random.default_rng(abs(hash(kind)) % 10000 + 7)

    if kind == "hook_impact":
        # Punchy sub-drop + crisp airy transient for Frame 0 hook attention grab
        dur = 0.34
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        freq = 155.0 * np.exp(-t * 9.5) + 48.0
        phase = 2 * np.pi * np.cumsum(freq) / SR
        sub = np.sin(phase) * _env(n, 0.002, 8.5)
        sparkle = (
            0.35 * np.sin(2 * np.pi * 1046.5 * t) * _env(n, 0.002, 22.0)
            + 0.25 * np.sin(2 * np.pi * 1568.0 * t) * _env(n, 0.003, 26.0)
        )
        sig = (0.75 * sub + 0.45 * sparkle) * 0.16 * vol

    elif kind == "whoosh":
        # Smooth band-swept air whoosh for beat / slide transitions
        dur = 0.22
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.normal(0, 1, n).astype(np.float32)
        # Moving window low-pass + pitch-swept sine body
        k = 18
        smooth = np.convolve(noise, np.ones(k, dtype=np.float32) / k, mode="same")
        sweep_f = 240.0 + 680.0 * np.sin(np.pi * t / dur)
        tone = np.sin(2 * np.pi * np.cumsum(sweep_f) / SR)
        bell = np.sin(np.pi * t / dur) ** 1.6
        sig = (0.65 * smooth * 2.4 + 0.35 * tone) * bell * 0.11 * vol

    elif kind == "slide":
        # Soft cloth/movement swish when Pip slides between center and side
        dur = 0.18
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.normal(0, 1, n).astype(np.float32)
        smooth = np.convolve(noise, np.ones(12, dtype=np.float32) / 12, mode="same")
        sweep = np.sin(2 * np.pi * np.cumsum(320 + 260 * (t / dur)) / SR)
        bell = np.sin(np.pi * t / dur) ** 1.8
        sig = (0.6 * smooth * 2.0 + 0.4 * sweep) * bell * 0.08 * vol

    elif kind == "pop":
        # Tactile upward pitch-pop for bubble cards & numbered list pills
        dur = 0.11
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        f = 340.0 + 520.0 * np.clip(t / 0.055, 0.0, 1.0) ** 0.7
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 28.0) * 0.13 * vol

    elif kind == "pop_hi":
        #Slightly brighter pop for 2nd/3rd/4th sequential items (musical staircase feel)
        dur = 0.11
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        f = 440.0 + 640.0 * np.clip(t / 0.055, 0.0, 1.0) ** 0.7
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 28.0) * 0.13 * vol

    elif kind == "bar_rise":
        # Rising marimba-synth sweep as chart bars animate upward
        dur = 0.28
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        f = 280.0 + 420.0 * (t / dur) ** 0.85
        ph = 2 * np.pi * np.cumsum(f) / SR
        sig = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * _env(n, 0.008, 9.0) * 0.10 * vol

    elif kind == "number_ding":
        # Crisp dual-harmonic bell + subtle thump when big stat badge slams in
        dur = 0.42
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        thump = np.sin(2 * np.pi * np.cumsum(130 * np.exp(-t * 14) + 55) / SR) * _env(n, 0.002, 16.0)
        bell = (
            np.sin(2 * np.pi * 880.0 * t) * _env(n, 0.002, 8.5)
            + 0.55 * np.sin(2 * np.pi * 1318.5 * t) * _env(n, 0.002, 11.0)
            + 0.25 * np.sin(2 * np.pi * 1760.0 * t) * _env(n, 0.002, 15.0)
        )
        sig = (0.45 * thump + 0.65 * bell) * 0.13 * vol

    elif kind == "good_ding":
        # Warm two-note major chime for green checkmark card in VS comparison
        dur = 0.34
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        n1 = np.sin(2 * np.pi * 659.25 * t) * _env(n, 0.002, 14.0)
        t2 = np.clip(t - 0.065, 0.0, None)
        m2 = (t >= 0.065).astype(np.float32)
        n2 = np.sin(2 * np.pi * 987.77 * t2) * np.exp(-t2 * 10.5) * m2
        sig = (0.6 * n1 + 0.75 * n2) * 0.12 * vol

    elif kind == "bad_buzz":
        # Soft, comical game-show low double-thud for red X card in VS comparison
        dur = 0.28
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        base = np.sin(2 * np.pi * 165.0 * t) + 0.45 * np.sin(2 * np.pi * 233.08 * t) + 0.2 * np.sin(2 * np.pi * 330.0 * t)
        sig = np.tanh(base * 1.3) * _env(n, 0.004, 12.0) * 0.10 * vol

    elif kind == "pose_tick":
        # Subtle expressive cartoon plip when Pip changes gesture (point_up, surprised, shrug, excited, wave)
        dur = 0.075
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        f = 520.0 + 280.0 * (t / dur)
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 42.0) * 0.075 * vol

    elif kind == "cta_click":
        # Crisp tactile UI double-click + downward chime on CTA arrow bounce
        dur = 0.24
        n = int(SR * dur)
        t = np.arange(n, dtype=np.float32) / SR
        c1 = np.sin(2 * np.pi * 1200.0 * t) * _env(n, 0.001, 55.0)
        t2 = np.clip(t - 0.07, 0.0, None)
        m2 = (t >= 0.07).astype(np.float32)
        c2 = np.sin(2 * np.pi * 1600.0 * t2) * np.exp(-t2 * 45.0) * m2
        sig = (c1 + 0.85 * c2) * 0.12 * vol

    else:
        sig = np.zeros(int(0.05 * SR), dtype=np.float32)

    out = _stereo(sig, pan=pan)
    _CACHE[key] = out
    return out


def mix_events(base_stereo, events):
    """Mix list of (time_sec, kind, vol, pan) into a copy of base_stereo (N, 2) at 48 kHz."""
    out = base_stereo.copy()
    total_n = len(out)
    for item in events:
        t_sec = item[0]
        kind = item[1]
        vol = item[2] if len(item) > 2 else 1.0
        pan = item[3] if len(item) > 3 else 0.0
        if t_sec < 0:
            continue
        idx = int(t_sec * SR)
        if idx >= total_n:
            continue
        clip = synth(kind, vol=vol, pan=pan)
        end = min(total_n, idx + len(clip))
        out[idx:end] += clip[: end - idx]
    return np.clip(out, -0.98, 0.98)


def events_for_short(beats, bt, segs):
    """Generate exact timestamped SFX list matching every visual action in render_pip.py."""
    ev = []
    # 1. Frame-0 Hook attention grab
    ev.append((0.02, "hook_impact", 1.0, 0.0))

    # 2. Beat transitions + board animations
    prev_board = beats[0]["kind"] in {"bars", "bubbles", "number", "vs"}
    for bi, (beat, (t0, t1)) in enumerate(zip(beats, bt)):
        kind = beat["kind"]
        data = beat.get("data")
        cur_board = kind in {"bars", "bubbles", "number", "vs"}

        if bi > 0:
            ev.append((t0, "whoosh", 0.95, 0.0))
            if cur_board != prev_board:
                ev.append((t0 + 0.05, "slide", 0.9, -0.25 if cur_board else 0.0))
        prev_board = cur_board

        if kind == "bubbles" and data:
            for i in range(len(data)):
                t_pop = t0 + 0.25 + i * 0.5
                if t_pop < t1 - 0.05:
                    ev.append((t_pop, "pop" if i % 2 == 0 else "pop_hi", 0.95, 0.25))
        elif kind == "bars" and data:
            for i in range(len(data)):
                t_bar = t0 + 0.30 + i * 0.35
                if t_bar < t1 - 0.05:
                    ev.append((t_bar, "bar_rise", 0.95, 0.2))
        elif kind == "number":
            ev.append((t0 + 0.08, "number_ding", 1.0, 0.2))
        elif kind == "vs" and data:
            for i, (title, _) in enumerate(data):
                t_vs = t0 + 0.25 + i * 0.9
                if t_vs < t1 - 0.05:
                    good = len(title) > 0 and (title.lower() in ("healthy", "evergreen") or beat.get("good") == i)
                    ev.append((t_vs, "good_ding" if good else "bad_buzz", 0.95, 0.25))
        elif kind == "cta":
            ev.append((t0 + 0.18, "cta_click", 1.0, 0.3))

    # 3. Expressive Pip pose changes inside beats
    expressive = {"surprised", "excited", "point_up", "point_right", "point_down", "shrug", "wave"}
    last_pose = None
    for sg in segs:
        p = sg["pose"]
        if p != last_pose and p in expressive and sg["t0"] > 0.25:
            # Avoid stacking directly on top of beat boundary whoosh within 80ms
            if all(abs(sg["t0"] - b0) > 0.12 for b0, _ in bt[1:]):
                ev.append((sg["t0"] + 0.03, "pose_tick", 0.85, -0.15))
        last_pose = p

    return ev


def events_for_lf(beats, segs):
    """Generate exact timestamped SFX list matching visual cards, rank reveals, lists & Pip poses in render_lf.py."""
    ev = []
    # Cold open subtle hook accent
    ev.append((0.52, "hook_impact", 0.80, -0.1))

    for bi, b in enumerate(beats):
        t0, t1 = b["t0"], b["t1"]
        D = t1 - t0
        k = b["kind"]
        if bi > 0 and k != "chapter":
            ev.append((t0 + 0.12, "whoosh", 0.65, -0.1))

        if k == "point":
            # Rank / point number reveal + tag pill pop
            ev.append((t0 + 0.16, "number_ding", 0.80, -0.25))
            if b.get("tag"):
                ev.append((t0 + 0.31, "pop_hi", 0.75, -0.15))
        elif k == "question":
            ev.append((t0 + 0.16, "pop_hi", 0.80, 0.0))
        elif k == "list":
            items = b.get("items", [])
            n = len(items)
            span = max(1.0, D * 0.75)
            base_off = 0.50 if n == 6 else 0.45
            for i in range(n):
                t_it = t0 + base_off + i * span / max(1, n)
                if t_it < t1 - 0.1:
                    ev.append((t_it, "pop" if i % 2 == 0 else "pop_hi", 0.75, -0.15))
        elif k == "end":
            ev.append((t0 + 0.90, "cta_click", 0.90, 0.0))

    expressive = {"surprised", "excited", "point_up", "point_left", "shrug", "wave"}
    last_pose = None
    for sg in segs:
        p = sg["pose"]
        if p != last_pose and p in expressive and sg["t0"] > 1.0:
            ev.append((sg["t0"] + 0.04, "pose_tick", 0.65, 0.35))
        last_pose = p

    return ev

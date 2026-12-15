#!/usr/bin/env python3
"""
Pip Explains — Autonomous ChannelOps Agent
Loop: Observe -> Plan -> Act -> Verify -> Repeat
"""
import argparse
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETS_DIR = os.path.join(BASE_DIR, ".secrets")
IDEATION_FILE = os.path.join(BASE_DIR, "ideation", "new_ideas_2026-12.md")
LOG_FILE = os.path.join(BASE_DIR, "agent", "agent_log.md")
MEMORY_FILE = os.path.join(BASE_DIR, "agent", "memory.json")


def refresh_token():
    with open(f"{SECRETS_DIR}/youtube_token.json") as f:
        d = json.load(f)
    with open(f"{SECRETS_DIR}/youtube_client.json") as f:
        cs = json.load(f)
    cfg = cs.get("installed") or cs.get("web") or cs
    body = urllib.parse.urlencode({
        "client_id": cfg["client_id"],
        "client_secret": cfg["client_secret"],
        "refresh_token": d["refresh_token"],
        "grant_type": "refresh_token",
    }).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=body, method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        d["token"] = json.loads(r.read().decode())["access_token"]
    with open(f"{SECRETS_DIR}/youtube_token.json", "w") as f:
        json.dump(d, f, indent=2)
    return d["token"]


def yt_get(url, tok):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def observe(tok):
    ch = yt_get("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics,contentDetails&mine=true", tok)["items"][0]
    stats = ch["statistics"]
    pl_id = ch["contentDetails"]["relatedPlaylists"]["uploads"]

    end_d = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    start_d = (datetime.now(timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%d")
    ana = yt_get(
        f"https://youtubeanalytics.googleapis.com/v2/reports?ids=channel==MINE&startDate={start_d}&endDate={end_d}"
        "&metrics=views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage",
        tok,
    )
    row = ana.get("rows", [[0, 0, 0, 0]])[0]

    pl = yt_get(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&playlistId={pl_id}&maxResults=25", tok)
    vids = [it["contentDetails"]["videoId"] for it in pl.get("items", [])]
    scheduled = []
    if vids:
        vdata = yt_get(f"https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id={','.join(vids)}", tok)
        for v in vdata.get("items", []):
            pa = v["status"].get("publishAt")
            if pa:
                scheduled.append({"id": v["id"], "title": v["snippet"]["title"], "publishAt": pa})

    return {
        "views": int(stats.get("viewCount", 0)),
        "subscribers": int(stats.get("subscriberCount", 0)),
        "videos": int(stats.get("videoCount", 0)),
        "avd_sec": float(row[2]),
        "avp_pct": float(row[3]),
        "scheduled": sorted(scheduled, key=lambda x: x["publishAt"]),
    }


def plan(obs):
    actions = []
    if obs["avp_pct"] < 120.0:
        actions.append(f"AVP is {obs['avp_pct']:.1f}% (target 120-200%): enforce 15-18s seamless-loop Shorts.")
    if len(obs["scheduled"]) < 4:
        actions.append(f"Queue has {len(obs['scheduled'])} scheduled videos: generate next Short from {IDEATION_FILE}.")
    else:
        actions.append(f"Queue healthy ({len(obs['scheduled'])} scheduled). Monitor next publish.")
    return actions


def act(obs):
    if len(obs["scheduled"]) >= 7:
        return "Queue full (>=7 scheduled for 7/day); no upload needed."
    import subprocess, sys
    sys.path.insert(0, os.path.join(BASE_DIR, "render"))
    sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))
    sys.path.insert(0, os.path.join(BASE_DIR, "youtube_api"))
    try:
        import render_pip as RP
        import yt_schedule
    except Exception as e:
        return f"Render/upload modules not available in this runner ({e})."

    TOPIC_BANK = [
        {
            "id": "SH-AUTO-1", "ep": 60, "title": "Why Some Products Feel More Premium", "series": "TECH MATH",
            "beats": [
                {"vo": "Cheap headphones aren't actually lighter by accident.", "ost": "FAKE WEIGHT?!", "kind": "hook"},
                {"vo": "Companies literally glue hidden metal weights inside remotes and headphones,", "ost": "HIDDEN METAL WEIGHTS", "kind": "fact"},
                {"vo": "because your brain automatically assumes heavier equals higher quality.", "ost": "HEAVIER = PREMIUM", "kind": "fact"},
                {"vo": "They even engineer the exact sound a car door makes when it slams,", "ost": "ENGINEERED THUD", "kind": "fact"},
                {"vo": "and that's the exact reason why...", "ost": "THE REAL TRICK", "kind": "cta"},
            ],
        },
        {
            "id": "SH-AUTO-2", "ep": 61, "title": "How the Dead Internet Secretly Influences You", "series": "AI MATH",
            "beats": [
                {"vo": "Half the comments you read online aren't even human anymore.", "ost": "50% BOTS?!", "kind": "hook"},
                {"vo": "AI bot farms flood viral posts with fake agreement in seconds,", "ost": "FAKE CONSENSUS", "kind": "fact"},
                {"vo": "tricking recommendation algorithms into boosting the topic to real people.", "ost": "ALGO HIJACK", "kind": "fact"},
                {"vo": "Once you see thousands of likes, your brain treats it as social proof,", "ost": "MANUFACTURED PROOF", "kind": "fact"},
                {"vo": "and that's the exact reason why...", "ost": "THE DEAD INTERNET", "kind": "cta"},
            ],
        },
        {
            "id": "SH-AUTO-3", "ep": 62, "title": "The Velocity of Money Explained in 15 Seconds", "series": "MONEY MATH",
            "beats": [
                {"vo": "Printing trillions of dollars doesn't cause inflation if nobody spends it.", "ost": "PRINTING =/= INFLATION?!", "kind": "hook"},
                {"vo": "If one twenty-dollar bill changes hands ten times in a week,", "ost": "$20 X 10 HANDS", "kind": "fact"},
                {"vo": "it creates two hundred dollars of real economic activity.", "ost": "$200 GDP", "kind": "fact"},
                {"vo": "When that money sits idle in bank reserves, velocity crashes,", "ost": "VELOCITY CRASH", "kind": "fact"},
                {"vo": "and that's the exact reason why...", "ost": "THE REAL MATH", "kind": "cta"},
            ],
        },
        {
            "id": "SH-AUTO-4", "ep": 63, "title": "Which Rich Country Is the Most Screwed", "series": "ECONOMICS",
            "beats": [
                {"vo": "One of the richest countries on Earth is quietly running out of workers.", "ost": "RICHEST = SCREWED?!", "kind": "hook"},
                {"vo": "South Korea's birth rate dropped to zero point seven two,", "ost": "0.72 BIRTH RATE", "kind": "fact"},
                {"vo": "meaning every hundred workers will soon be replaced by just thirty-five.", "ost": "100 -> 35 WORKERS", "kind": "fact"},
                {"vo": "Fewer workers means fewer taxpayers funding pensions and healthcare,", "ost": "PENSION COLLAPSE", "kind": "fact"},
                {"vo": "and that's the exact reason why...", "ost": "THE REAL MATH", "kind": "cta"},
            ],
        },
    ]
    mem_data = json.load(open(MEMORY_FILE)) if os.path.exists(MEMORY_FILE) else {}
    used = set(mem_data.get("used_topics", []))
    s = next((t for t in TOPIC_BANK if t["title"] not in used), TOPIC_BANK[len(used) % len(TOPIC_BANK)])
    used.add(s["title"])
    mem_data["used_topics"] = sorted(used)
    with open(MEMORY_FILE, "w") as mf:
        json.dump(mem_data, mf, indent=2)
    full_vo = " ".join(b["vo"] for b in s["beats"])
    raw, aud, vid = "audio/SH-AUTO_raw.mp3", "audio/SH-AUTO.mp3", "videos/SH-AUTO.mp4"
    try:
        os.makedirs("audio", exist_ok=True)
        os.makedirs("videos", exist_ok=True)
        subprocess.run(["edge-tts", "--voice", "en-US-AndrewNeural", "--text", full_vo, "--write-media", raw], check=True)
        subprocess.run(["ffmpeg", "-y", "-i", raw, "-filter:a", "atempo=1.18", "-b:a", "192k", aud], check=True)
        import numpy as np, re, pip as P, imageio_ffmpeg
        from PIL import Image, ImageDraw, ImageFont
        ff = imageio_ffmpeg.get_ffmpeg_exe()
        fp = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        f_pill, f_head, f_cap = ImageFont.truetype(fp, 38), ImageFont.truetype(fp, 68), ImageFont.truetype(fp, 56)
        probe = subprocess.run([ff, "-i", aud], capture_output=True, text=True)
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", probe.stderr)
        dur = int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3)) if m else 15.0
        FPS, W, H = 18, 1080, 1920
        total_frames = max(1, int(dur * FPS))
        words = full_vo.split()
        chunks = [" ".join(words[i:i+3]).upper() for i in range(0, len(words), 3)]
        cmd = [ff, "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-", "-i", aud, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", vid]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        poses = list(P.POSES.keys())
        for fi in range(total_frames):
            prog = fi / total_frames
            frame = Image.new("RGB", (W, H), (18, 18, 26))
            d = ImageDraw.Draw(frame)
            d.rounded_rectangle([(W//2 - 210, 90), (W//2 + 210, 156)], radius=33, fill=(255, 115, 0))
            d.text((W//2, 123), "PIP EXPLAINS", font=f_pill, fill=(255, 255, 255), anchor="mm")
            b_idx = min(len(s["beats"]) - 1, int(prog * len(s["beats"])))
            d.text((W//2, 310), s["beats"][b_idx]["ost"], font=f_head, fill=(255, 115, 0), anchor="mm")
            pip_img, _ = P.draw_pip(640, st={"pose": P.POSES[poses[(fi // 30) % len(poses)]], "mouth": 0.4 + 0.4 * abs(np.sin(fi * 0.6)), "t": fi / FPS})
            frame.paste(pip_img, ((W - pip_img.width)//2, 560), pip_img)
            cap = chunks[min(len(chunks) - 1, int(prog * len(chunks)))]
            d.text((W//2 + 4, 1524), cap, font=f_cap, fill=(0, 0, 0), anchor="mm")
            d.text((W//2, 1520), cap, font=f_cap, fill=(255, 255, 255), anchor="mm")
            d.rectangle([(0, H - 12), (int(W * prog), H)], fill=(255, 115, 0))
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        proc.wait()
        pub_at = (datetime.now(timezone.utc) + timedelta(hours=12)).strftime("%Y-%m-%dT%H:00:00Z")
        body = {
            "snippet": {"title": f"{s['title']} #Shorts", "description": f"{s['title']}\n\n#Shorts #PipExplains", "tags": ["Pip Explains", "Shorts"], "categoryId": "28"},
            "status": {"privacyStatus": "private", "publishAt": pub_at, "selfDeclaredMadeForKids": False},
        }
        res = yt_schedule.yt_upload(vid, body, ["snippet", "status"])
        return f"Uploaded {res.get('id')} scheduled for {pub_at}"


    except Exception as e:
        return f"Act error: {e}"


def verify_and_log(obs, actions, act_result):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    entry = (
        f"\n## Run {ts} (LIVE)\n"
        f"- **Observe:** {obs['views']:,} views | {obs['subscribers']} subs | {obs['videos']} videos | "
        f"AVD {obs['avd_sec']:.1f}s | AVP {obs['avp_pct']:.1f}% | Scheduled: {len(obs['scheduled'])}\n"
        f"- **Plan:** " + " ; ".join(actions) + "\n"
        f"- **Act:** {act_result}\n"
    )
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    print(entry.strip())


def research_viral(tok):
    since = (datetime.now(timezone.utc) - timedelta(days=14)).strftime("%Y-%m-%dT%H:%M:%SZ")
    q = urllib.parse.quote("why AI OR tech OR money explained #shorts")
    sr = yt_get(
        f"https://www.googleapis.com/youtube/v3/search?part=snippet&type=video&videoDuration=short"
        f"&order=viewCount&publishedAfter={since}&maxResults=15&q={q}",
        tok,
    )
    vids = [it["id"]["videoId"] for it in sr.get("items", []) if it.get("id", {}).get("videoId")]
    trends = []
    if vids:
        vd = yt_get(f"https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={','.join(vids)}", tok)
        for v in vd.get("items", []):
            trends.append({
                "id": v["id"],
                "title": v["snippet"]["title"],
                "views": int(v["statistics"].get("viewCount", 0)),
            })
    return sorted(trends, key=lambda x: x["views"], reverse=True)


def score_history(tok):
    end_d = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    start_d = (datetime.now(timezone.utc) - timedelta(days=30)).strftime("%Y-%m-%d")
    ana = yt_get(
        f"https://youtubeanalytics.googleapis.com/v2/reports?ids=channel==MINE&startDate={start_d}&endDate={end_d}"
        "&dimensions=video&metrics=views,averageViewDuration,averageViewPercentage&sort=-views&maxResults=15",
        tok,
    )
    rows = ana.get("rows", [])
    winners = [{"video_id": r[0], "views": int(r[1]), "avd": float(r[2]), "avp": float(r[3])} for r in rows if float(r[3]) >= 100.0]
    avg_avp = sum(float(r[3]) for r in rows) / max(1, len(rows))
    target_sec = 15 if avg_avp < 120.0 else 18
    mem = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "top_videos": [{"video_id": r[0], "views": int(r[1]), "avd": float(r[2]), "avp": float(r[3])} for r in rows[:5]],
        "winners_100plus_avp": winners,
        "recommended_target_sec": target_sec,
        "viral_trends": research_viral(tok),
        "active_strategy": (
            "contradiction_open_loop + 15s_seamless_loop" if avg_avp < 80.0
            else ("rewatch_easter_egg + silence_drop" if avg_avp < 120.0 else "replicate_winning_formula")
        ),
        "visual_rules": [
            "0-1s bold visual hook (2-3 word curiosity title + focal number)",
            "uncluttered center stage with thick-outlined 2D graphics",
            "1.5-2s micro-movement / pose or board state change",
            "high-contrast karaoke captions in lower-center safe zone",
        ],
    }
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(mem, f, indent=2)
    return mem


def main():
    tok = refresh_token()
    obs = observe(tok)
    mem = score_history(tok)
    actions = plan(obs)
    actions.append(f"Self-learning target_sec={mem['recommended_target_sec']}s (100%+ AVP winners: {len(mem['winners_100plus_avp'])})")
    if mem["winners_100plus_avp"]:
        actions.append(f"WINNER DETECTED ({mem['winners_100plus_avp'][0]['video_id']}): make 3 follow-up Shorts on this exact angle + link Related Video to 6fngeAqkEwA / HyZFCP0BBDc.")
    else:
        actions.append("Hook rule: frame-1 shocking number/contradiction + pin curiosity comment + link Related Video to 6fngeAqkEwA / HyZFCP0BBDc.")
    act_result = act(obs)
    verify_and_log(obs, actions, act_result)


if __name__ == "__main__":
    main()

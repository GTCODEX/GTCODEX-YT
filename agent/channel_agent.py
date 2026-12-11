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

SECRETS_DIR = "/home/user/channelops/.secrets"
IDEATION_FILE = "/home/user/channelops/ideation/new_ideas_2026-12.md"
LOG_FILE = "/home/user/channelops/agent/agent_log.md"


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


def verify_and_log(obs, actions):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    entry = (
        f"\n## Run {ts} (LIVE)\n"
        f"- **Observe:** {obs['views']:,} views | {obs['subscribers']} subs | {obs['videos']} videos | "
        f"AVD {obs['avd_sec']:.1f}s | AVP {obs['avp_pct']:.1f}% | Scheduled: {len(obs['scheduled'])}\n"
        f"- **Plan:** " + " ; ".join(actions) + "\n"
    )
    with open(LOG_FILE, "a") as f:
        f.write(entry)
    print(entry.strip())


def main():
    tok = refresh_token()
    obs = observe(tok)
    actions = plan(obs)
    verify_and_log(obs, actions)


if __name__ == "__main__":
    main()

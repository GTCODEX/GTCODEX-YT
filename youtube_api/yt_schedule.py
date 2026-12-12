"""Schedule a day's videos on YouTube: Drive -> YouTube (private + publishAt), thumbnail, cross-links.
   python3 yt_schedule.py day3.json [--only SH-015,...]
Results -> <plan>.results.json (resumable: already-uploaded ids are skipped)."""
import json, os, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', '.secrets'); CLIENT = json.load(open(os.path.join(D, 'youtube_client.json')))
TMP = '/home/user/.cache/ytq'; os.makedirs(TMP, exist_ok=True)
CHUNK = 32 * 1024 * 1024
_tok = {}

def log(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)

def token(profile='youtube'):
    t = _tok.get(profile)
    if t and time.time() < t['exp'] - 120: return t['t']
    rt = json.load(open(os.path.join(D, f'{profile}_token.json')))['refresh_token']
    body = urllib.parse.urlencode({'client_id': CLIENT['client_id'], 'client_secret': CLIENT['client_secret'], 'refresh_token': rt, 'grant_type': 'refresh_token'}).encode()
    j = json.load(urllib.request.urlopen(urllib.request.Request('https://oauth2.googleapis.com/token', data=body), timeout=30))
    _tok[profile] = {'t': j['access_token'], 'exp': time.time() + j.get('expires_in', 3600)}; return j['access_token']

def req(method, url, data=None, headers=None, raw=False, ok=(200, 201), profile='youtube'):
    h = {'Authorization': f'Bearer {token(profile)}'}; h.update(headers or {})
    if isinstance(data, (dict, list)): data = json.dumps(data).encode(); h['Content-Type'] = 'application/json; charset=UTF-8'
    r = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        resp = urllib.request.urlopen(r, timeout=600)
        return resp if raw else json.load(resp)
    except urllib.error.HTTPError as e:
        if raw and e.code in ok: return e
        raise RuntimeError(f'{method} {url.split("?")[0]} -> {e.code}: {e.read().decode()[:800]}')

def drive_find(name):
    """Find a file by exact name, or by 'prefix|suffix'. Used when original ids 404 (files migrated to another Drive)."""
    if '|' in name:
        pre, suf = name.split('|', 1)
        q = f"name contains '{pre.replace(chr(39), chr(92)+chr(39))}' and trashed = false"
    else:
        pre, suf = name, ''
        q = f"name = '{name.replace(chr(39), chr(92)+chr(39))}' and trashed = false"
    j = req('GET', 'https://www.googleapis.com/drive/v3/files?' + urllib.parse.urlencode({'q': q, 'fields': 'files(id,name,size)',
            'includeItemsFromAllDrives': 'true', 'supportsAllDrives': 'true', 'pageSize': 50}), profile='drive')
    hits = [f for f in j.get('files', []) if f['name'].startswith(pre) and f['name'].endswith(suf)]
    if not hits: raise RuntimeError(f'Drive file not found by name: {name}')
    return hits[0]['id']

def drive_download(fid, path, name=None):
    if os.path.exists(path) and os.path.getsize(path) > 0: return path
    try:
        resp = req('GET', f'https://www.googleapis.com/drive/v3/files/{fid}?alt=media&supportsAllDrives=true', raw=True, profile='drive')
    except RuntimeError as e:
        if not name or not any(c in str(e) for c in ('404', '403')): raise
        fid = drive_find(name); log('  resolved by name ->', fid)
        resp = req('GET', f'https://www.googleapis.com/drive/v3/files/{fid}?alt=media&supportsAllDrives=true', raw=True, profile='drive')
    with open(path + '.part', 'wb') as f:
        while True:
            b = resp.read(4 * 1024 * 1024)
            if not b: break
            f.write(b)
    os.rename(path + '.part', path); return path

def yt_upload(path, body, parts):
    size = os.path.getsize(path)
    url = 'https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=' + ','.join(parts)
    init = req('POST', url, data=json.dumps(body).encode(), raw=True,
               headers={'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
    loc = init.headers['Location']; off = 0
    with open(path, 'rb') as f:
        while off < size:
            f.seek(off); chunk = f.read(CHUNK); end = off + len(chunk) - 1
            for attempt in range(5):
                try:
                    r = urllib.request.Request(loc, data=chunk, method='PUT', headers={'Authorization': f'Bearer {token()}',
                        'Content-Length': str(len(chunk)), 'Content-Range': f'bytes {off}-{end}/{size}'})
                    try:
                        resp = urllib.request.urlopen(r, timeout=600); return json.load(resp)
                    except urllib.error.HTTPError as e:
                        if e.code == 308:
                            rng = e.headers.get('Range'); off = int(rng.split('-')[1]) + 1 if rng else 0
                            log(f'  uploaded {off/1e6:.0f}/{size/1e6:.0f} MB'); break
                        if e.code in (500, 502, 503, 504): raise ConnectionError(e.code)
                        raise RuntimeError(f'upload {e.code}: {e.read().decode()[:800]}')
                except (ConnectionError, TimeoutError, urllib.error.URLError) as e:
                    log('  retry', attempt, e); time.sleep(5 * (attempt + 1))
            else:
                raise RuntimeError('upload failed after retries')
    raise RuntimeError('upload ended without a response')

def set_thumb(vid, path):
    data = open(path, 'rb').read()
    return req('POST', f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=media',
               data=data, headers={'Content-Type': 'image/jpeg'})

def add_to_playlist(vid, playlist_id):
    body = {'snippet': {'playlistId': playlist_id, 'resourceId': {'kind': 'youtube#video', 'videoId': vid}}}
    url = 'https://www.googleapis.com/youtube/v3/playlistItems?part=snippet'
    for attempt in range(6):
        try:
            return req('POST', url, data=body)
        except RuntimeError as e:
            if any(x in str(e) for x in ('409', '500', '502', '503', '504')) and attempt < 5:
                time.sleep(0.5 * (attempt + 1)); continue
            raise

def main():
    plan_f = sys.argv[1]; plan = json.load(open(plan_f))
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else plan['order']
    res_f = plan_f.replace('.json', '.results.json')
    res = json.load(open(res_f)) if os.path.exists(res_f) else {}
    save = lambda: json.dump(res, open(res_f, 'w'), indent=1)
    url = lambda k: f"https://youtu.be/{res[k]['videoId']}" if k in res and res[k].get('videoId') else ''
    for k in only:
        it = plan['items'][k]
        expected_playlists = set(it.get('playlists', []))
        done_playlists = set(res.get(k, {}).get('playlistsAdded', []))
        if res.get(k, {}).get('videoId') and res[k].get('thumb') != 'pending' and expected_playlists.issubset(done_playlists):
            log(k, 'already done', res[k]['videoId']); continue
        if not res.get(k, {}).get('videoId'):
            desc = it['description'].replace('{LF003_URL}', url('LF-003') or 'linked on the channel').replace('{SH011_URL}', ('\n' + url('SH-011')) if url('SH-011') else '')
            localizations = it.get('localizations') or {'en': {'title': it['title'], 'description': desc}}
            body = {'snippet': {'title': it['title'], 'description': desc, 'tags': it['tags'], 'categoryId': '24',
                                'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
                    'status': {'privacyStatus': 'private', 'publishAt': it['publishAt'], 'selfDeclaredMadeForKids': False,
                               'embeddable': True, 'license': 'youtube', 'publicStatsViewable': True},
                    'localizations': localizations,
                    'paidProductPlacementDetails': {'hasPaidProductPlacement': False}}
            log(k, 'downloading from Drive')
            vp = drive_download(it['video'], f'{TMP}/{k}.mp4', it.get('names', {}).get('video')); log(k, f'{os.path.getsize(vp)/1e6:.0f} MB, uploading to YouTube')
            try:
                v = yt_upload(vp, body, ['snippet', 'status', 'localizations', 'paidProductPlacementDetails'])
            except RuntimeError as e:
                if 'paidProductPlacementDetails' not in str(e): raise
                log(k, 'paidProductPlacementDetails part rejected, retrying without it'); body.pop('paidProductPlacementDetails')
                v = yt_upload(vp, body, ['snippet', 'status', 'localizations'])
            res[k] = {'videoId': v['id'], 'url': f"https://youtu.be/{v['id']}", 'publishAt': v['status'].get('publishAt'),
                      'privacy': v['status'].get('privacyStatus'), 'uploadStatus': v['status'].get('uploadStatus'), 'thumb': 'pending'}
            save(); log(k, 'UPLOADED', res[k]); os.remove(vp)
        # thumbnail (Shorts: vertical first, fallback 16:9; may need processing to finish)
        for key in ['thumb', 'thumbFallback']:
            if not it.get(key): continue
            fid = it[key]
            tp = drive_download(fid, f'{TMP}/{k}-{key}.jpg', it.get('names', {}).get(key))
            try:
                set_thumb(res[k]['videoId'], tp); res[k]['thumb'] = 'set'; log(k, 'thumbnail set'); break
            except RuntimeError as e:
                log(k, 'thumbnail failed', str(e)[:300]); res[k]['thumb'] = 'pending'; res[k]['thumbError'] = str(e)[:300]
        added = res[k].setdefault('playlistsAdded', [])
        for playlist_id in it.get('playlists', []):
            if playlist_id in added: continue
            add_to_playlist(res[k]['videoId'], playlist_id)
            added.append(playlist_id); save(); log(k, 'added to playlist', playlist_id)
        save()
    # cross-link: add SH-011 URL into LF-003 description
    if url('LF-003') and url('SH-011') and not res['LF-003'].get('crosslinked'):
        it = plan['items']['LF-003']
        desc = it['description'].replace('{SH011_URL}', '\n' + url('SH-011'))
        v = req('GET', f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={res['LF-003']['videoId']}")['items'][0]
        sn = v['snippet']; sn['description'] = desc
        req('PUT', 'https://www.googleapis.com/youtube/v3/videos?part=snippet', data={'id': res['LF-003']['videoId'], 'snippet': sn})
        res['LF-003']['crosslinked'] = True; save(); log('LF-003 description now links SH-011')
    log('DONE', json.dumps(res))

if __name__ == '__main__':
    main()

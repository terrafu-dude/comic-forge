#!/usr/bin/env python3
"""Render one comic panel via ComfyUI: POST /prompt -> poll /history -> GET /view -> POST /free.

Usage: render.py <workflow.json> <out.png> [seed]
Overrides node 3 text (positive prompt), node 6 seed, node 5 size from workflow file.
"""
import json, sys, time, urllib.request, urllib.parse, os

BASE = 'http://local-comfyui:8188'

def post(path, payload):
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(),
                                 headers={'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, 'BODY:', e.read().decode()[:3000])
        raise

def get(path):
    return urllib.request.urlopen(BASE + path, timeout=60)

def main():
    wf_path, out_path = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else None
    wf = json.load(open(wf_path))
    if seed is not None:
        wf['6']['inputs']['seed'] = seed
    seed_used = wf['6']['inputs']['seed']

    r = post('/prompt', {'prompt': wf})
    pid = r['prompt_id']
    print('prompt_id:', pid)

    # poll history
    deadline = time.time() + 600
    hist = None
    while time.time() < deadline:
        h = json.load(get('/history/' + pid))
        if pid in h:
            hist = h[pid]
            break
        time.sleep(3)
    if hist is None:
        print('TIMEOUT waiting for', pid); sys.exit(1)
    if hist.get('status', {}).get('status_str') == 'error':
        print('ERROR:', json.dumps(hist.get('status'))); sys.exit(1)

    outs = hist['outputs']
    img_info = None
    for node_id, o in outs.items():
        if 'images' in o:
            img_info = o['images'][0]
    if img_info is None:
        print('no image output'); sys.exit(1)

    qs = urllib.parse.urlencode({'filename': img_info['filename'],
                                 'subfolder': img_info.get('subfolder', ''),
                                 'type': img_info.get('type', 'output')})
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with get('/view?' + qs) as resp, open(out_path, 'wb') as f:
        f.write(resp.read())
    print('saved:', out_path, os.path.getsize(out_path), 'bytes, seed:', seed_used)

    # always free
    try:
        post('/free', {'unload_all': False})
        print('freed model')
    except Exception as e:
        print('free failed:', e)

if __name__ == '__main__':
    main()
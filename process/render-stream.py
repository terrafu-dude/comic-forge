#!/usr/bin/env python3
"""Stream render driver — implements process/image-pipeline.md §8.5-8.6.

workflows/comic-panel-stream.json is a template, never POSTed as-is. This
driver substitutes the §8.5 tokens (identity blocks verbatim from the stream
bible, scene block, action, style block, bare-int seed, stream-namespaced
filename prefix), then runs the §7 loop: POST /prompt -> poll /history ->
GET /view -> POST /free (always, even on error).

Subcommands:
  render  assemble + submit one render, save image, write render-meta JSON
  log     append one seed-log row (schema §8.4) from a meta JSON + QA verdict
  dry     assemble only, print final prompt (no ComfyUI contact)

Examples:
  render-stream.py render --slug spooky --prefix spooky-003 --nnn 1 \
    --strip spooky-003 --panel 1 --char mort --seed 2026122002 \
    --scene "A cozy misty afterlife office: ..." \
    --action "Mort sits at the small desk ..." \
    --out streams/spooky/renders/panels/spooky-003/panel-1.png \
    --meta "$TMPDIR/meta-p1.json"
  render-stream.py log --meta "$TMPDIR/meta-p1.json" --qa pass
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = 'http://local-comfyui:8188'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF_REL = 'workflows/comic-panel-stream.json'
GUARD = 'no text, no labels, no arrows, no watermark.'


def sha(s):
    return 'sha256:' + hashlib.sha256(s.encode('utf-8')).hexdigest()


def load_bible(slug):
    """Return ({char_name: verbatim block}, style block) from streams/<slug>/characters.md."""
    path = os.path.join(REPO, 'streams', slug, 'characters.md')
    text = open(path, encoding='utf-8').read()
    sections = re.split(r'^## ', text, flags=re.M)[1:]
    blocks, style = {}, None
    for sec in sections:
        head = sec.split('\n', 1)[0].strip()
        fenced = re.findall(r'```\n(.*?)```', sec, flags=re.S)
        if head.lower().startswith('style block'):
            span = re.search(r'`([^`]+)`', sec)
            if not span:
                raise SystemExit('bible: no inline style block found in Style block section')
            style = span.group(1).strip()
        elif fenced:
            name = re.split(r'[—-]', head, maxsplit=1)[0].strip().lower()
            blocks[name] = fenced[0].strip()
    if style is None:
        raise SystemExit('bible: no Style block found')
    return blocks, style


def assemble(args):
    blocks, style = load_bible(args.slug)
    chars = [c.strip().lower() for c in args.chars.split(',') if c.strip()]
    identity = []
    for c in chars:
        if c not in blocks:
            raise SystemExit('bible: no identity block for character %r (have: %s)' % (c, sorted(blocks)))
        identity.append(blocks[c])
    wf = json.load(open(os.path.join(REPO, WF_REL), encoding='utf-8'))
    if args.negative:
        wf['4']['inputs']['text'] = args.negative  # §4 reroll negative ladder
    text = wf['3']['inputs']['text']
    for token, val in (('{{IDENTITY_BLOCKS}}', ' '.join(identity)),
                       ('{{SCENE_BLOCK}}', args.scene),
                       ('{{ACTION}}', args.action),
                       ('{{STYLE_BLOCK}}', style)):
        text = text.replace(token, val)
    if '{{' in text:
        raise SystemExit('unsubstituted token remains in node 3 text')
    wf['3']['inputs']['text'] = text
    wf['6']['inputs']['seed'] = int(args.seed)  # quoted token -> bare int
    fp = wf['8']['inputs']['filename_prefix']
    for token, val in (('{{SLUG}}', args.slug), ('{{PREFIX}}', args.prefix), ('{{NNN}}', str(args.nnn))):
        fp = fp.replace(token, val)
    wf['8']['inputs']['filename_prefix'] = fp
    return wf, text


def post(path, payload):
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(),
                                 headers={'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, 'BODY:', e.read().decode()[:3000], file=sys.stderr)
        raise


def do_render(args):
    wf, text = assemble(args)
    if args.dry:
        print('--- final node-3 prompt ---')
        print(text)
        print('--- seed:', wf['6']['inputs']['seed'], 'prefix:', wf['8']['inputs']['filename_prefix'])
        return
    r = post('/prompt', {'prompt': wf})
    pid = r['prompt_id']
    print('prompt_id:', pid)
    deadline = time.time() + 600
    hist = None
    while time.time() < deadline:
        h = json.load(urllib.request.urlopen(BASE + '/history/' + pid, timeout=60))
        if pid in h:
            hist = h[pid]
            break
        time.sleep(3)
    free_ok = False
    try:
        if hist is None:
            raise SystemExit('TIMEOUT waiting for ' + pid)
        status = hist.get('status', {}).get('status_str')
        if status == 'error':
            raise SystemExit('ERROR: ' + json.dumps(hist.get('status')))
        img_info = None
        for node_id, o in hist.get('outputs', {}).items():
            if 'images' in o:
                img_info = o['images'][0]
        if img_info is None:
            raise SystemExit('no image output')
        qs = urllib.parse.urlencode({'filename': img_info['filename'],
                                     'subfolder': img_info.get('subfolder', ''),
                                     'type': img_info.get('type', 'output')})
        out_abs = args.out if os.path.isabs(args.out) else os.path.join(REPO, args.out)
        os.makedirs(os.path.dirname(out_abs), exist_ok=True)
        with urllib.request.urlopen(BASE + '/view?' + qs, timeout=120) as resp:
            data = resp.read()
        with open(out_abs, 'wb') as f:
            f.write(data)
        print('saved:', args.out, len(data), 'bytes')
        meta = {
            'ts': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'stream': args.slug,
            'strip': args.strip,
            'panel': int(args.panel) if args.panel.isdigit() else args.panel,
            'char': None if args.char == 'null' else args.char,
            'scene_block_hash': args.scene_hash if args.scene_hash else sha(args.scene),
            'seed': wf['6']['inputs']['seed'],
            'prompt_sha': sha(text),
            'workflow': WF_REL,
            'render': args.out,
            'reroll': args.reroll,
            'prompt_id': pid,
            'bytes': len(data),
        }
        os.makedirs(os.path.dirname(args.meta), exist_ok=True)
        with open(args.meta, 'w', encoding='utf-8') as f:
            json.dump(meta, f, indent=1)
        print('meta:', args.meta, 'seed:', meta['seed'], 'prompt_sha:', meta['prompt_sha'])
    finally:
        # §7 step 5: POST /free after every job — always, even on error.
        # Tolerate empty/non-JSON bodies (ComfyUI /free may reply with none).
        try:
            req = urllib.request.Request(BASE + '/free',
                                         data=json.dumps({'unload_all': False}).encode(),
                                         headers={'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=30) as resp:
                resp.read()
            free_ok = True
            print('freed model')
        except Exception as e:
            print('free failed:', e, file=sys.stderr)
    if not free_ok:
        sys.exit(3)


def do_log(args):
    meta = json.load(open(args.meta, encoding='utf-8'))
    row = {k: meta[k] for k in ('ts', 'stream', 'strip', 'panel', 'char',
                                'scene_block_hash', 'seed', 'prompt_sha', 'workflow')}
    row['render'] = args.render or meta['render']
    row['reroll'] = meta['reroll']
    row['qa'] = args.qa
    path = os.path.join(REPO, 'process', 'seed-log.jsonl')
    with open(path, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row, separators=(',', ':')) + '\n')
    print('logged:', json.dumps(row))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('render')
    r.add_argument('--slug', required=True)
    r.add_argument('--prefix', required=True)
    r.add_argument('--nnn', required=True)
    r.add_argument('--strip', required=True)
    r.add_argument('--panel', required=True, help='int or hero-NN')
    r.add_argument('--char', default='null', help='first name, or null for group shots')
    r.add_argument('--chars', default=None, help='comma list for identity blocks (default: --char)')
    r.add_argument('--scene', required=True)
    r.add_argument('--action', required=True)
    r.add_argument('--seed', required=True)
    r.add_argument('--reroll', type=int, default=0)
    r.add_argument('--scene-hash', default=None, help='override scene_block_hash (e.g. n/a)')
    r.add_argument('--negative', default=None, help='override node-4 negative (§4 reroll ladder)')
    r.add_argument('--out', required=True)
    r.add_argument('--meta', required=True)
    r.add_argument('--dry', action='store_true')
    r.set_defaults(fn=do_render)
    g = sub.add_parser('log')
    g.add_argument('--meta', required=True)
    g.add_argument('--qa', required=True, help='pass | fail:<reason>')
    g.add_argument('--render', default=None, help='override render path (e.g. rejected attempt)')
    g.set_defaults(fn=do_log)
    args = ap.parse_args()
    if args.cmd == 'render' and not args.chars:
        args.chars = args.char
    args.fn(args)


if __name__ == '__main__':
    main()
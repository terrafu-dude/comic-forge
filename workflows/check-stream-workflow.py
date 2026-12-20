#!/usr/bin/env python3
"""Dry structural check: workflows/comic-panel-stream.json vs comic-panel.json.

No network, no ComfyUI POST. Verifies:
  1. Node graph identical (ids, class_types, links) to the validated base workflow.
  2. Only nodes 3 (prompt), 6 (seed), 8 (output prefix) differ from base.
  3. Expected placeholder tokens present; no stray tokens.
  4. Substituting a sample stream yields a valid API-format prompt
     (int seed, 4-part prompt order, stream-namespaced output prefix).
"""
import json, re, sys

BASE = "/opt/data/projects/comic-forge/workflows/comic-panel.json"
STREAM = "/opt/data/projects/comic-forge/workflows/comic-panel-stream.json"

EXPECTED_TOKENS = {"{{IDENTITY_BLOCKS}}", "{{SCENE_BLOCK}}", "{{ACTION}}", "{{STYLE_BLOCK}}", "{{SEED}}", "{{SLUG}}", "{{PREFIX}}", "{{NNN}}"}
GUARD = "no text, no labels, no arrows, no watermark."

def load(p):
    with open(p) as f:
        return json.load(f)

def links(node):
    return {k: v for k, v in node["inputs"].items() if isinstance(v, list)}

fails = []
def check(cond, msg):
    print(("PASS" if cond else "FAIL"), "-", msg)
    if not cond:
        fails.append(msg)

base, tmpl = load(BASE), load(STREAM)

# 1. graph identity
check(set(base) == set(tmpl), f"node id sets equal: {sorted(base)} vs {sorted(tmpl)}")
check(all(base[n]["class_type"] == tmpl[n]["class_type"] for n in base), "class_type per node identical")
check(all(links(base[n]) == links(tmpl[n]) for n in base), "link structure identical (nodes 1,2,4,5,7 wiring)")

# 2. only 3/6/8 differ
diff = {n for n in base if base[n] != tmpl[n]}
check(diff == {"3", "6", "8"}, f"changed nodes are exactly prompt/seed/output: {sorted(diff)}")

# nodes 1,2,4,5,7 byte-equal
check(all(json.dumps(base[n], sort_keys=True) == json.dumps(tmpl[n], sort_keys=True)
          for n in ("1","2","4","5","7")), "nodes 1,2,4,5,7 unchanged (ckpt, VAE, negative guard, latent, decode)")

# 3. placeholder tokens
raw = open(STREAM).read()
found = set(re.findall(r"\{\{[A-Z_]+\}\}", raw))
check(found == EXPECTED_TOKENS, f"placeholder set exact: {sorted(found)}")
check(tmpl["4"]["inputs"]["text"] == "no text, no labels, no arrows, no watermark",
      "node 4 negative = global guard literal (never varies per stream)")

# 4. substitution dry run (ai-tech sample)
sample = {
    "{{IDENTITY_BLOCKS}}": "Watt, a slender desk lamp character with a warm filament face and bent brass neck.",
    "{{SCENE_BLOCK}}": "Home office desk at night, monitor glow, cable clutter in the background.",
    "{{ACTION}}": "Watt leans over a laptop screen, confused, one shade arm raised.",
    "{{STYLE_BLOCK}}": "Clean-line 2D cartoon style, soft flat shading.",
    "{{SEED}}": "2026122001",
    "{{SLUG}}": "ai-tech",
    "{{PREFIX}}": "tech",
    "{{NNN}}": "001",
}
sub = raw
for k, v in sample.items():
    if k == "{{SEED}}":
        # seed placeholder is a quoted JSON string; renderer swaps the whole
        # quoted token for a bare integer (KSampler seed must be int).
        sub = sub.replace('"' + k + '"', v)
    else:
        sub = sub.replace(k, v)
out = json.loads(sub)

check(isinstance(out["6"]["inputs"]["seed"], int), "after substitution node 6 seed is an int")
check(out["6"]["inputs"]["seed"] == 2026122001, "seed substituted correctly")

text = out["3"]["inputs"]["text"]
parts = [sample["{{IDENTITY_BLOCKS}}"], sample["{{SCENE_BLOCK}}"], sample["{{ACTION}}"], sample["{{STYLE_BLOCK}}"], GUARD.rstrip(".")]
pos = [text.find(p) for p in parts]
check(all(p >= 0 for p in pos) and pos == sorted(pos), "prompt parts appear in assembly order 1-2-3-4(+guard)")
check(text.endswith(GUARD), "prompt ends with global guard literal")
check("  " not in text.strip(), "single-space separation between parts")

prefix = out["8"]["inputs"]["filename_prefix"]
check(prefix == "comic_forge/ai-tech/tech-001", f"output prefix stream-namespaced: {prefix}")

# sampler settings frozen (pipeline §1)
ks = out["6"]["inputs"]
check((ks["steps"], ks["cfg"], ks["sampler_name"], ks["scheduler"], ks["denoise"]) == (4, 1.0, "euler", "simple", 1.0),
      "FLUX schnell sampler settings frozen (steps=4 cfg=1.0 euler simple denoise=1.0)")
lat = out["5"]["inputs"]
check((lat["width"], lat["height"], lat["batch_size"]) == (1024, 1024, 1), "latent 1024x1024 batch 1")

print()
if fails:
    print(f"RESULT: {len(fails)} CHECK(S) FAILED"); sys.exit(1)
print("RESULT: ALL STRUCTURAL CHECKS PASSED (no ComfyUI contact)")
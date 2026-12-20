# Comic Forge — Image Pipeline (ComfyUI / FLUX.1-schnell)

Task: t_e5425bbf · Stack: ComfyUI 0.15.0 @ http://local-comfyui:8188, ROCm GPU,
checkpoint `flux1-schnell.safetensors`, VAE `ae.safetensors`.
Workflow file: `workflows/comic-panel.json` (API format, nodes 1–8, validated by real render).

---

## 1. Per-panel prompt assembly (exact recipe)

Every panel prompt is built by concatenating four parts **in this order**, single space
between parts. Node 3 (positive CLIPTextEncode) receives the whole string.

```
[IDENTITY BLOCK(S)] [SCENE BLOCK] [ACTION/BEAT] [STYLE + NEGATIVE SUFFIX]
```

1. **Identity block — verbatim, never paraphrased.** Copy the character's block
   character-for-character from the strip's stream bible `streams/<slug>/characters.md`
   (never from another stream; never from the shelved `characters/characters.md`). One block per character
   appearing in the panel; **max 2 characters per strip** (bible constraint). Names only
   as first names. Do not edit wording even to "fix" it — consistency comes from identical text.
2. **Scene block — shared per strip.** Write ONE setting description for the strip
   (location, time of day, lighting, background props, palette) and reuse it **verbatim
   in all 4 panels** of that strip. This is the scene-continuity mechanism. Store it in the
   strip's script front-matter (or a `scenes/<strip>.md` file) before rendering anything.
3. **Action/beat.** One sentence: what the character(s) are doing in THIS panel
   (pose, expression, interaction with props). This is the only part that changes panel to panel.
4. **Style + negative suffix — always appended:** the strip's stream style block from
   `streams/<slug>/characters.md` §Style block (e.g. ai-tech baseline:
   `Clean-line 2D cartoon style, soft flat shading.`) followed by the unchanged global
   guard `no text, no labels, no arrows, no watermark.`
   (The identity blocks already carry the style clause; the suffix re-asserts it and carries the
   anti-gibberish guard. Node 4 negative prompt = `no text, no labels, no arrows, no watermark`.)

**Sampler settings (FLUX schnell — do not change per panel):**
KSampler: `seed=<logged seed>`, `steps=4`, `cfg=1.0`, `sampler=euler`, `scheduler=simple`,
`denoise=1.0`; `EmptySD3LatentImage` 1024×1024 (batch 1). Panels that need a different aspect:
change width/height only (multiples of 16), keep everything else.

**Worked example (Nadia, panel 1 of a kitchen strip):**
> Nadia, human woman in her early 30s, tall and slim, upright posture, dark brown hair in a tight low bun, rectangular glasses. Mustard-yellow cardigan, white shirt, navy trousers, red canvas tote bag stuffed with supplies. Warm muted palette: mustard, navy, cream. Clean-line 2D cartoon style, soft flat shading, friendly expressive face. In a small apartment kitchen, morning light through a window, simple counters and a dish rack in the background. She stands holding the manual of a self-drying dish rack, expression confident, a pile of color-coded tabs beside her. Clean-line 2D cartoon style, soft flat shading. no text, no labels, no arrows, no watermark.

## 2. Reference-image policy (hero refs)

- **Build once:** render each character's hero sheet — neutral standing pose, plain
  background, front + three-quarter view (bible §Casting notes). Prompt = identity block
  verbatim + `Neutral standing pose, plain light-gray background, full body visible head to toe,
  character reference sheet style.` + negative suffix. Store as
  `streams/<slug>/renders/hero/<name>.png` (per-stream; see §8).
  **Status: `renders/hero-01.png` (Nadia) rendered and QA-passed 2026-12-19, seed 2026121901 — legacy single-cast proof render, shelved reference.**
  Mo and Sam heroes still to render (same recipe, their blocks, new seeds).
- **When to use hero refs:** text-only FLUX holds identity well for 1 character, but drift
  accumulates over many panels. Use the hero image as visual reference when:
  1. the character's face/hair must be exact in a close-up panel;
  2. a reroll keeps drifting from the approved look (attach hero + keep seed-log discipline);
  3. two characters must be distinguishable at a glance in a two-shot.
- **How (current stack):** no IPAdapter installed (see §6 audit), so refs are used by
  (a) human/vision QA against the hero, and (b) if a reference-conditioning custom node is
  installed later, load hero via `LoadImage` into it. Do not block the pipeline on refs.
- **Approval gate:** a hero image becomes canonical only after vision QA (§5) passes;
  rejected heroes get rerolled per §4 and the new seed logged.

## 3. Seed log format

File: `process/seed-log.jsonl` — one JSON object per line, appended after every render
(including rerolls and rejects). Fields:

```json
{"ts":"2026-12-19T12:00:00Z","stream":"<slug>","strip":"s001","panel":1,"char":"nadia","scene_block_hash":"sha256:ab12…","seed":2026121901,"prompt_sha":"sha256:cd34…","workflow":"workflows/comic-panel.json","render":"renders/s001-p1.png","reroll":0,"qa":"pass|fail:<reason>"}
```

- `stream` — REQUIRED since the multi-stream update: the registry slug the render belongs to (stream-namespaced log; `process/stream-architecture.md` §3.5).
- `seed` — the exact KSampler seed used (reproducible rerender).
- `prompt_sha` — sha256 of the full assembled prompt string (detects accidental edits).
- `scene_block_hash` — sha256 of the scene block (proves all 4 panels shared one scene).
- `reroll` — 0 for first attempt, 1–2 for rerolls (see §4).
- `qa` — verdict from §5; a `fail` line stays in the log (audit trail, never deleted).
- Hero renders use `strip:"hero"`, `panel:"hero-01"` etc.

**Reproducibility rule:** to recreate any panel exactly, reuse its `seed` + `prompt_sha`
prompt + workflow file. One change per reroll (see §4).

## 4. Reroll policy

- **Max 2 rerolls per panel** (attempts: seed A, then B, then C — stop and escalate after).
- **One change per reroll.** Change exactly ONE of: seed, action text, or scene-block detail.
  Never rewrite the identity block, never change sampler settings between rerolls of the same
  panel. Log which one changed in the seed-log line.
- **Stricter negative on reroll:** rerolls append to the negative prompt:
  attempt 1 negative = `no text, no labels, no arrows, no watermark`
  attempt 2 negative = `no text, no labels, no arrows, no watermark, no extra fingers, no distorted hands, no duplicate character`
  attempt 3 negative = attempt 2 + `, no blurry face, no messy linework`
  (Add the same clauses to the positive suffix if the failure was compositional.)
- **New seed every attempt** — never reuse a failed seed for the same prompt.
- After 2 rerolls without a pass: block the strip, comment on the ticket with the 3 prompts +
  seeds + QA reasons. Do not silently ship a failing panel.

## 5. QA step (mandatory, every render)

**No render counts as done until `vision_analyze` passes it.** Checklist per image:

1. Identity match vs hero/identity block: hair, glasses, palette, signature props, build.
2. Character count correct (1 or 2, never 3+ unless trio scene; no duplicates/clones).
3. Anatomy: hands/fingers, limbs, face — no distortions.
4. **No text, labels, arrows, watermarks, or gibberish lettering anywhere** (FLUX failure mode).
5. Scene matches the strip's scene block (location, lighting, background props).
6. Action/beat readable — the gag is legible at panel size.
7. Style consistent with previous approved panels of the strip.

Verdict (`pass` / `fail:<reason>`) goes into the seed log. Failed QA → §4 reroll.
Vision QA is done by the rendering agent itself before it logs `pass`.

## 6. Custom-node audit (evidence, 2026-12-19)

Method: `GET /object_info` (638 node classes) + targeted probes.

| Capability | Installed? | Evidence |
|---|---|---|
| IPAdapter (reference conditioning) | **NO** | `IPAdapterUnifiedLoader`, `IPAdapterAdvanced`, `IPAdapter` all absent from object_info; zero nodes match `ipadapter` regex |
| LoRA load (per-character later) | **YES** | core `LoraLoader`, `LoraLoaderModelOnly` present |
| LoRA train/save | YES (core nodes present) | `TrainLoraNode`, `LoraModelLoader`, `SaveLoRA`, `LoraSave` present — feasibility exists but untested; treat as future option, not pipeline dependency |
| FLUX latent node | YES | `EmptySD3LatentImage` (used by workflow) |
| FreeU | YES | present, unused by this pipeline |

**Feasibility verdict:** IPAdapter = no (would require installing ComfyUI-IPAdapter-Plus +
downloading models — out of scope, flag to coordinator if desired). Per-character LoRA =
yes, loaders installed; train nodes present but unverified. Pipeline therefore runs
text-only + hero-ref QA, with LoRA as the designated upgrade path if character drift becomes
a problem.

## 7. Render procedure (how to actually run it)

1. Assemble prompt per §1, pick/log seed per §3.
2. `POST /prompt` with `workflows/comic-panel.json` (override node 3 text, node 6 seed,
   node 5 size if needed).
3. Poll `GET /history/<prompt_id>` until status done (error → log + §4).
4. `GET /view?filename=…&type=output` → save to `renders/`.
5. `POST /free {"unload_all": false}` — **always, even on error** (frees VRAM on the ROCm box).
6. Vision QA per §5, log verdict per §3, reroll per §4 if needed.

Reference implementation: `render.py` in the t_e5425bbf workspace (POST → poll → /view → /free,
prints HTTP error bodies).

---

## 8. Multi-stream contract (spec: `process/stream-architecture.md`)

Implemented by t_0dbdb40a. Every content stream (`ai-tech`, `spooky`, `axolotl` per
`streams/streams.md`) renders with its OWN style and cast. Nothing creative crosses a
stream boundary; only process docs, `workflows/`, the global negative guard, and pipeline
mechanics are shared.

### 8.1 Per-stream style block (art-style suffix)

Prompt part 4 is no longer a global fixed suffix — it is the **strip's stream style block**
plus the unchanged global guard. Source of truth: `streams/<slug>/characters.md` §Style block
(final wording confirmed by hero QA; until then, the proposed wording from
`stream-architecture.md` §3.3):

| slug | style block (proposed until hero QA) |
|---|---|
| ai-tech | `Clean-line 2D cartoon style, soft flat shading.` (proven baseline) |
| spooky | `Cute-spooky 2D cartoon style, soft flat shading, rounded shapes, muted dark palette with warm accents.` |
| axolotl | `Soft pastel 2D cartoon style, gentle rounded shapes, flat shading, calm aquarium-light palette.` |

Part 4 = style block + global guard `no text, no labels, no arrows, no watermark.`
The guard is anti-gibberish infrastructure — it NEVER varies per stream (node 4 negative
is the same literal for every stream).

### 8.2 Per-stream identity blocks

- Consumed **only** from the strip's stream bible `streams/<slug>/characters.md` (§1 part 1).
- Copied **verbatim**, character-for-character, into every prompt featuring that character;
  never paraphrased, never edited, never borrowed from another stream, never from the
  shelved `characters/characters.md`.
- Max 2 characters per strip; first names only in prompts (unchanged).
- A character reused across niches must be re-authored in the new stream's bible with a
  new block — there is no cross-stream block reuse, not even "as a starting point".

### 8.3 Per-stream hero-ref dirs

| Asset | Path |
|---|---|
| Hero refs | `streams/<slug>/renders/hero/<name>.png` |
| Panels | `streams/<slug>/renders/panels/<prefix>-NNN/panel-1..4.png` |
| Strips | `streams/<slug>/renders/strips/<prefix>-NNN.png` |

Build recipe unchanged (§2): identity block verbatim + neutral standing pose + plain
background, rendered with the stream's style block. Heroes are canonical only after
vision QA against the stream's own bible + style block. `renders/hero-01.png` (legacy
Nadia) stays as shelved proof-of-pipeline reference.

### 8.4 Seed log — namespaced by stream slug

One shared append-only file `process/seed-log.jsonl`; **every new row carries a required
`stream` field** (registry slug). Row schema (field order shown):

```json
{"ts":"<ISO-8601 Z>","stream":"<slug>","strip":"<prefix>-NNN | hero","panel":<int | "hero-NN">,"char":"<first name | null>","scene_block_hash":"sha256:… | n/a","seed":<int>,"prompt_sha":"sha256:…","workflow":"workflows/comic-panel-stream.json","render":"streams/<slug>/renders/…","reroll":<0|1|2>,"qa":"pass | fail:<reason>"}
```

Example row (first ai-tech panel render):

```json
{"ts":"2026-12-20T12:00:00Z","stream":"ai-tech","strip":"tech-001","panel":1,"char":"watt","scene_block_hash":"sha256:ab12…","seed":2026122001,"prompt_sha":"sha256:cd34…","workflow":"workflows/comic-panel-stream.json","render":"streams/ai-tech/renders/panels/tech-001/panel-1.png","reroll":0,"qa":"pass"}
```

Rules: `render` paths are stream-scoped, so the log self-documents its namespace. Hero
rows carry the stream too (`"strip":"hero","panel":"hero-01"`). Legacy rows without a
`stream` field stay as-is — treat them as the shelved single-cast lane. Reproducibility
unchanged: `seed` + `prompt_sha` + workflow file recreates any panel.

### 8.5 Workflow parameterization — `workflows/comic-panel-stream.json`

Template of the validated `comic-panel.json` (identical node graph 1–8; only nodes 3, 6,
8 carry stream variables). It is a **template, never POSTed as-is** — the renderer
substitutes tokens before `POST /prompt`:

| Injection point | Token | Value source |
|---|---|---|
| Node 3 `text` part 1 | `{{IDENTITY_BLOCKS}}` | verbatim block(s) from `streams/<slug>/characters.md`, space-joined |
| Node 3 `text` part 2 | `{{SCENE_BLOCK}}` | scene block from the strip script front-matter |
| Node 3 `text` part 3 | `{{ACTION}}` | this panel's action/beat sentence |
| Node 3 `text` part 4 | `{{STYLE_BLOCK}}` | `streams/<slug>/characters.md` §Style block (global guard is a literal already baked into node 3) |
| Node 6 `seed` | `"{{SEED}}"` | fresh logged integer seed — replace the **quoted** token with a bare int (KSampler seed must be int) |
| Node 8 `filename_prefix` | `{{SLUG}}`, `{{PREFIX}}`, `{{NNN}}` | registry slug + script id → `comic_forge/<slug>/<prefix>-<NNN>` (collision-free per stream; rename on download to §8.3 paths) |

Nodes 1, 2, 4, 5, 7 (checkpoint, VAE, negative guard, 1024×1024 latent, decode) and all
sampler settings are frozen — identical for every stream. Reroll negative-ladder (§4)
applies to node 4 exactly as before.

**Dry structural check (no ComfyUI contact, no renders):** template graph verified
byte-identical to `comic-panel.json` except nodes 3/6/8; placeholder set exact; sample
substitution (ai-tech / tech-001) yields valid API-format prompt — int seed, 4-part order
1→2→3→4→guard, single-space separation, stream-namespaced prefix, frozen sampler settings
(4/1.0/euler/simple/1.0). Result: **15/15 PASS** (2026-12-19). Re-run the durable checker
`workflows/check-stream-workflow.py` after any workflow edit (it re-validates graph
parity + substitution; no ComfyUI contact).

### 8.6 Stream render procedure (delta over §7)

Same POST → poll → /view → /free loop, with these stream-scoped deltas:

1. Workflow file = `workflows/comic-panel-stream.json` (substitute per §8.5), not
   `comic-panel.json`.
2. Prompt parts sourced from the stream's bible + script (§8.1–8.2), never cross-stream.
3. Output saved to `streams/<slug>/renders/…` (§8.3); seed-log row carries `stream` (§8.4).
4. QA (§5) compares against the **stream's** hero refs and style block; QA report path
   `process/qa-reports/<slug>/<prefix>-NNN.md`.
5. **Gate: a stream renders only when `active`** in `streams/streams.md` (first script
   GATE-1 APPROVE'd). `planning` streams never render — dry checks only.

### 8.7 Operator note (per `process/agent-roster.md`)

- **`coder` operates renders for every stream** — heroes, panels, strips under
  `streams/<slug>/renders/`, workflow maintenance, seed-log rows with the `stream` field.
  One profile, per-stream queues; cadence of each stream is independent.
- **`sysop` QA is independent per stream** — never the profile that rendered (writer ≠
  coder ≠ sysop); reports under `process/qa-reports/<slug>/`.
- `writer` authors per-stream bibles (identity blocks + style block); `coder` consumes
  them verbatim and never edits them (reroll policy §4).
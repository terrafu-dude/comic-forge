# Stream architecture — the multi-stream factory

Ticket: t_ffbbe840 · Direction: David, 2026-12-19 — the factory produces **many content
streams (niches)**; each stream has its OWN characters and plots, kept internally
consistent. First streams: `ai-tech`, `spooky`, `axolotl`.

Status of old docs: `characters/characters.md` (Nadia/Mo/Sam) and `scripts/pilot-01..05`
are **shelved reference** — kept on disk, never deleted, never used for new work. All new
work is per-stream.

---

## 1. Stream definition

A **stream** is one content lane with four owned components:

1. **Niche** — the subject world (AI/tech everyday life, light spooky, axolotl tank life).
2. **Own cast** — 2–3 original characters, each with one dominant quirk (behavioral rule)
   and a verbatim FLUX identity block. Cast never crosses streams.
3. **Own visual style** — a per-stream style block (the art-style suffix clause) that
   replaces the old global fixed suffix in prompt assembly.
4. **Own script lane** — its own idea batches, numbered scripts, approval history, and
   renders, all namespaced by slug.

**Hard boundary rule:** nothing creative crosses a stream boundary — no shared characters,
no borrowed identity blocks, no cross-stream style reuse, no mixed-stream idea batches.
The only shared assets are: process docs, `workflows/`, `research/` (gag-structure theory,
reference analysis), the global negative-prompt guard, and pipeline mechanics.

### 1.1 Stream registry — `streams/streams.md`

The registry is the single source of truth for which streams exist. Markdown table, one
row per stream:

| Field | Rule |
|---|---|
| `slug` | lowercase, hyphenated, unique. **Immutable once any script exists** (script IDs, log lines, and packet paths reference it forever). |
| `display name` | human label used in David-facing packages ("AI/Tech", "Spooky (light)", "Axolotl"). |
| `prefix` | 2–6 lowercase chars, unique per stream. Prefixes script/strip IDs: `tech-001`, `spooky-001`, `axo-001`. |
| `status` | `planning` \| `active` \| `shelved`. See transitions below. |
| `cast file` | `streams/<slug>/characters.md` — required sections in §3.1. |
| `style block ref` | `streams/<slug>/characters.md#style-block`. |

**Status transitions:**
- `planning` — row exists; bible/scripts being produced; nothing may render.
- `active` — set by `default` when the stream's **first script receives GATE-1 APPROVE**.
- `shelved` — David says so; files stay on disk, no new work, no renders.

Registry as created 2026-12-19 (file written to `streams/streams.md`):

| slug | display name | prefix | status | cast file | style block ref |
|---|---|---|---|---|---|
| ai-tech | AI/Tech | tech | planning | streams/ai-tech/characters.md | streams/ai-tech/characters.md#style-block |
| spooky | Spooky (light) | spooky | planning | streams/spooky/characters.md | streams/spooky/characters.md#style-block |
| axolotl | Axolotl | axo | planning | streams/axolotl/characters.md | streams/axolotl/characters.md#style-block |

New streams get appended here (§5 spin-up). Workers never invent a second registry.

---

## 2. Per-stream layout

```
/opt/data/projects/comic-forge/
├── streams/
│   ├── streams.md                  ← THE registry (§1.1)
│   └── <slug>/                     e.g. ai-tech/
│       ├── characters.md           ← per-stream cast bible (required sections, §3.1)
│       ├── ideas/
│       │   └── idea-batch-NNN.md   ← per-stream idea batches (numbering per stream)
│       ├── scripts/
│       │   └── <prefix>-NNN.md     ← scripts; revisions <prefix>-NNN-r2 (cap 2)
│       └── renders/
│           ├── hero/<name>.png     ← per-stream hero refs
│           ├── panels/<prefix>-NNN/panel-1..4.png
│           └── strips/<prefix>-NNN.png
├── process/                        ← SHARED: roster, workflows, pipeline, this doc, logs
├── workflows/                      ← SHARED: ComfyUI JSON (parameterized per stream)
├── research/                       ← SHARED: gag-structures, reference-analysis
├── review/packets/<slug>/          ← SHARED dir, per-stream namespacing
│   ├── gate1/<prefix>-NNN.md + <prefix>-NNN-brief.md
│   └── gate2/batch-NNN.html (contact sheets)
├── characters/                     ← SHELVED (original single-cast bible, reference)
├── scripts/                        ← SHELVED (template stays live; pilot-01..05 reference)
└── renders/                        ← shared proof renders only (hero-01 legacy); per-stream renders live under streams/
```

Rules:
- **Numbering is per-stream.** Each stream numbers ideas, scripts, and batches from 001
  with its own prefix. `tech-007` and `axo-007` are different strips; the number alone is
  never a global ID.
- **Shared logs stay single-file but stream-namespaced** (one `stream` field/column on
  every line — §3.4, §4). Never one log per stream: `default` and David audit across
  streams from one place.
- QA reports: `process/qa-reports/<slug>/<prefix>-NNN.md` (per-stream subdir, shared tree).
- Nothing durable goes in scratch workspaces (GC'd); every worker copies finals here.

---

## 3. Consistency model per stream

Consistency mechanics are unchanged from the single-cast pipeline — the **scope** of each
mechanism moves from "the project" to "the stream".

### 3.1 Per-stream cast bible — `streams/<slug>/characters.md` (required sections)

Every stream bible MUST contain, in order:

1. Header: slug, display name, registry status.
2. `## Cast at a glance` — table: name | concept | dominant quirk (behavioral rule) |
   palette/signature.
3. One section per character (2–3): concept · quirk stated as a behavioral rule ·
   **visual identity block** (≤60 words, fenced code block, prompt-ready) · 2 voice sample
   lines · 3 gag uses of the quirk.
4. `## Style block` — the stream's art-style suffix clause (see §3.3). Exact wording is
   final only after the first hero refs pass QA; until then it is the proposed wording.
5. `## Tone guard` — what this stream never targets (global rule: no cruelty; per-stream
   trim, e.g. spooky stays cute, axolotl menace stays gentle).
6. `## Categories` — the stream's situation-category set, used by idea entries (§4 edit to
   writing-approval-workflow.md). Example ai-tech: `tech | work | home/chores | food`.

### 3.2 Per-stream identity blocks

- Identity blocks live ONLY in the stream's bible; copied **verbatim** into every panel
  prompt featuring that character (unchanged rule from image-pipeline §1).
- **No quoted text in any identity block.** Quoted strings inside an identity block leak
  into renders as lettering/watermarks (axo-005 QA 2026-12-20,
  `process/qa-reports/axolotl/axo-005.md`: "evidence."/"@VIDENCE" in 4 of 9 Sprout
  attempts). Describe props in plain words; quotes belong in voice lines and script
  prose only, never inside the fenced identity block.
- **Never borrow a block across streams** — not even "as a starting point". A character
  reused across niches must be re-authored in the new stream's bible with a new block.
- Max 2 characters per strip (global rule, unchanged). First names only in prompts.
- The shelved `characters/characters.md` blocks (Nadia/Mo/Sam) are reference only.

### 3.3 Per-stream style block (art-style suffix)

Prompt assembly order is unchanged:

```
[IDENTITY BLOCK(S)] [SCENE BLOCK] [ACTION/BEAT] [STREAM STYLE BLOCK + GLOBAL NEGATIVE GUARD]
```

The old fixed suffix `Clean-line 2D cartoon style, soft flat shading.` becomes
**per-stream**: part 4 of the prompt is the stream's `## Style block` clause + the
**unchanged global guard** `no text, no labels, no arrows, no watermark.` (the guard is
anti-gibberish infrastructure, never varies per stream).

Proposed initial style blocks (writers finalize wording in each bible; hero QA confirms):

| slug | proposed style block |
|---|---|
| ai-tech | `Clean-line 2D cartoon style, soft flat shading.` (pipeline's proven baseline) |
| spooky | `Cute-spooky 2D cartoon style, soft flat shading, rounded shapes, muted dark palette with warm accents.` |
| axolotl | `Soft pastel 2D cartoon style, gentle rounded shapes, flat shading, calm aquarium-light palette.` |

Reroll policy is unchanged (one change per reroll; **never** the identity block or style
block — those are consistency infrastructure).

### 3.4 Per-stream hero refs

- Path: `streams/<slug>/renders/hero/<name>.png`. Build recipe unchanged (image-pipeline
  §2: identity block verbatim + neutral standing pose + plain background).
- A hero is canonical only after `sysop` vision QA passes; heroes are QA'd against the
  stream's own bible and style block.
- `renders/hero-01.png` (legacy Nadia) stays as proof-of-pipeline reference only.

### 3.5 Seed log — namespaced by stream slug

One shared file, `process/seed-log.jsonl` (append-only, never deleted). **Every row now
carries a required `stream` field** — this is the namespacing mechanism. New schema
(first field after `ts`):

```json
{"ts":"2026-12-20T12:00:00Z","stream":"ai-tech","strip":"tech-001","panel":1,"char":"<name>","scene_block_hash":"sha256:ab12…","seed":2026121901,"prompt_sha":"sha256:cd34…","workflow":"workflows/comic-panel-stream.json","render":"streams/ai-tech/renders/panels/tech-001/panel-1.png","reroll":0,"qa":"pass"}
```

- `render` paths are stream-scoped (`streams/<slug>/renders/...`), so the log self-documents
  its namespace.
- Hero rows carry the stream too: `"stream":"<slug>","strip":"hero","panel":"hero-01"`.
- Legacy rows (pre-multi-stream, no `stream` field) stay as-is; treat them as the shelved
  single-cast lane.
- Reproducibility rule unchanged: `seed` + `prompt_sha` + workflow file recreates any panel.
- Workflow parameterization (how style/identity are injected per stream): owned by `coder`
  per ticket t_0dbdb40a — `workflows/comic-panel-stream.json` or documented overrides of
  node 3 (prompt text) in `workflows/comic-panel.json`.

### 3.6 Scene blocks and QA

Unchanged: one scene block per strip, stored in the script front-matter, reused verbatim
across the strip's 4 panels; QA checklist (image-pipeline §5) runs per render, with items
1 and 7 now compared against the **stream's** hero refs and style block.

---

## 4. Shared-doc deltas (exact edits)

All edits below are **APPLIED** as of this ticket (recorded here so the change is auditable
and any worker can verify state). File → edit list, old → new.

### 4.1 `process/writing-approval-workflow.md`

1. **Inputs line (header):** `` `characters/characters.md` (the living cast bible) `` →
   `` `streams/<slug>/characters.md` (per-stream cast bible; see `process/stream-architecture.md`) ``.
2. **Stage 1 artifact:** `` `research/idea-batch-NNN.md` `` →
   `` `streams/<slug>/ideas/idea-batch-NNN.md` `` (NNN per-stream sequence).
3. **Stage 1 batch rules — add bullet:** "Every idea batch belongs to exactly ONE stream;
   batches never mix streams; the batch header carries the stream slug."
4. **Idea entry format:** Characters line → `<1–2 names from the stream's characters.md;
   trio only for group scenes>`; Category line → `<from the stream's category set in
   streams/<slug>/characters.md §Categories>`.
5. **Stage 2 input doc 2:** `characters/characters.md` → `streams/<slug>/characters.md`.
6. **Stage 2 artifact:** `` `scripts/draft-NNN.md` `` →
   `` `streams/<slug>/scripts/<prefix>-NNN.md` ``; add note: "IDs are stream-scoped — each
   stream numbers from 001 with its registry prefix (`tech-001`, `spooky-001`, `axo-001`);
   `draft-NNN` elsewhere in this doc means `<prefix>-NNN` within the stream."
7. **Stage 3 checkable render gate:** `grep '^STATUS:' scripts/draft-NNN.md` →
   `grep '^STATUS:' streams/<slug>/scripts/<prefix>-NNN.md`.
8. **Approval-log line format:** `| <date> | draft-NNN | <verdict> | <notes verbatim> | <ticket> |`
   → `| <date> | <slug> | <prefix>-NNN | <verdict> | <notes verbatim> | <ticket> |`.
9. **Stage 4 criterion 3:** hero refs `renders/hero/*.png` →
   `streams/<slug>/renders/hero/*.png`.
10. **Cross-reference notes:** the `characters/bible.md` note now also states: the original
    single-cast bible `characters/characters.md` is SHELVED reference; per-stream bibles are
    authoritative.

### 4.2 `process/image-pipeline.md`

1. **§1 part 1:** identity blocks copied from `characters/characters.md` → from the strip's
   stream bible `streams/<slug>/characters.md`; never from another stream, never from the
   shelved bible.
2. **§1 part 4:** fixed suffix sentence → the strip's stream style block
   (`streams/<slug>/characters.md` §Style block) + unchanged global guard
   `no text, no labels, no arrows, no watermark.` (node 4 negative unchanged).
3. **§2 hero refs:** store path `renders/hero/<name>.png` →
   `streams/<slug>/renders/hero/<name>.png`; `hero-01.png` status note marked legacy/shelved.
4. **§3 seed log:** schema gains required `stream` field (example row in §3.5 above);
   `render` paths stream-scoped.
5. **§8 appended — multi-stream contract** (implementation owned by `coder`, t_0dbdb40a):
   injection points documented (node 3 prompt text per stream; workflow parameterization),
   per-stream operator note, dry structural check only — no renders until a stream is
   `active`.

### 4.3 `process/interactive-design.md`

1. **§1.1 Gate 1 packet paths:** `review/packets/gate1/draft-NNN.md` →
   `review/packets/<slug>/gate1/<prefix>-NNN.md` (+ `-brief.md`).
2. **§1.1 brief contents:** hero-ref path → `streams/<slug>/renders/hero/`; brief carries
   the stream display name; ask line → *"approve / revise / reject <prefix>-NNN — <title>
   (<display name>)?"*.
3. **§1.2 Gate 2 sources:** strip `renders/strips/strip-NNN.png` →
   `streams/<slug>/renders/strips/<prefix>-NNN.png`; script source →
   `streams/<slug>/scripts/<prefix>-NNN.md`; prompt log "filtered to the strip" →
   "filtered to **stream + strip** (`stream` field + strip id)".
4. **§1.3 batch HTML:** `review/packets/gate2/…` → `review/packets/<slug>/gate2/…`.
5. **§2.1/§2.2 artifact changes:** all `scripts/draft-NNN.md` references →
   `streams/<slug>/scripts/<prefix>-NNN.md`; approval/delivery log lines carry the slug
   column (per §4.1 edit 8).
6. **§3.1 feedback-log line:** `| <date> | <draft/strip id> | … |` →
   `| <date> | <slug> | <prefix>-NNN | <gate + verdict> | <note verbatim> | <tag> |`.
7. **§3.3 doc-routing table:** `character-identity` → `streams/<slug>/characters.md` +
   hero rerender `streams/<slug>/renders/hero/<name>.png`; `render-defect` → stream style
   block or §4 negative ladder (unchanged file).
8. **§4 cadence:** add "Gate 1 batches are single-stream — a package never mixes slugs."
9. **§5 known drift:** add note that `characters/characters.md` + pilots are shelved
   reference; per-stream bibles are authoritative.

### 4.4 `process/agent-roster.md`

1. **`writer` section:** input `characters/bible.md` → `streams/<slug>/characters.md`;
   artifacts `scripts/draft-NNN.md` → `streams/<slug>/scripts/<prefix>-NNN.md` and
   `characters/bible.md` → per-stream `streams/<slug>/characters.md` bibles.
2. **`coder` section:** consumes approved `streams/<slug>/scripts/<prefix>-NNN.md` +
   stream bible identity blocks + `streams/<slug>/renders/hero/*.png`; produces
   `streams/<slug>/renders/{hero,panels,strips}/…`; seed log is
   **`process/seed-log.jsonl`** with a `stream` field (fixes the stale
   `renders/seed-log.md` reference flagged in interactive-design §5).
3. **`sysop` section:** QA report path → `process/qa-reports/<slug>/<prefix>-NNN.md`.
4. **Stage-map table:** stage 2/5/6/7 artifact paths updated to the stream-scoped paths
   above; Gate 2 presents `streams/<slug>/renders/strips/<prefix>-NNN.png`.

### 4.5 `scripts/template.md`

1. **§0 rule 3:** "Only bible characters (Nadia / Mo / Sam)" → "Only characters from the
   strip's stream bible (`streams/<slug>/characters.md`); never another stream's cast."
2. **§0 rule 5:** clarified for streams — the premise MAY be niche-specific (that's the
   point of a stream), but the joke must land for anyone who lives in that niche: no
   vendor in-jokes, no jargon walls, no continuity knowledge required.
3. **§1 metadata header:** add line `- **Stream:** <slug> (<display name>)`; "Characters
   used" → names from the stream bible.
4. **§5 FLUX handoff:** identity blocks come from the stream bible, not
   `characters.md`.

---

## 5. New-stream spin-up template (stream N+1)

### 5.1 Checklist (owner in brackets)

1. [ ] **David** states: niche + tone in one line + display name. (No card needed —
   `default` files it.)
2. [ ] **`default`**: pick a free `slug` (kebab-case) and `prefix` (2–6 chars); append the
   registry row to `streams/streams.md` with `status: planning`.
3. [ ] **`default`**: create `streams/<slug>/{ideas,scripts,renders/hero,renders/panels,renders/strips}`.
4. [ ] **`writer`**: produce `streams/<slug>/characters.md` — 2–3 ORIGINAL characters,
   all six required sections from §3.1 (identity blocks ≤60 words, style block, tone
   guard, categories). Fresh cast: never reuse another stream's characters.
5. [ ] **`researcher`**: first idea batch → `streams/<slug>/ideas/idea-batch-001.md`
   (5–8 premises, stream categories only).
6. [ ] **`writer`**: 3–5 scripts → `streams/<slug>/scripts/<prefix>-001..NN.md`,
   template-audited. **Nothing renders** — Gate 1 first.
7. [ ] **David** GATE-1 approves one script → **`default`** flips registry status to
   `active` and queues renders.
8. [ ] **`coder`**: render hero refs (`streams/<slug>/renders/hero/`) with the stream's
   style block; **`sysop`** QA confirms identity + style → style block wording becomes
   final (§3.3).
9. [ ] Stream is live. Cadence per stream is independent of other streams' queues.

### 5.2 Registry row template (copy into `streams/streams.md`)

```markdown
| <slug> | <Display Name> | <prefix> | planning | streams/<slug>/characters.md | streams/<slug>/characters.md#style-block |
```

### 5.3 `streams/<slug>/characters.md` skeleton (copy for new bibles)

```markdown
# <Display Name> — stream bible

- **slug:** <slug> · **prefix:** <prefix> · **status:** planning
- **Niche/tone:** <one line from David>

## Cast at a glance
| Name | Concept | Dominant quirk (behavioral rule) | Palette / signature |
|---|---|---|---|

## <Character 1> — <concept>
**Quirk:** <behavioral rule, one sentence>
**Visual identity block** (≤60 words, verbatim in every prompt):
```
<identity block>
```
**Voice:** "<sample 1>" · "<sample 2>"
**Gag uses:** 1) … 2) … 3) …
(repeat per character, 2–3 total)

## Style block
<art-style suffix clause — final after first hero QA>

## Tone guard
<what this stream never targets>

## Categories
<comma-separated situation categories for idea entries>
```

### 5.4 What David fills vs what workers produce

| Who | Produces |
|---|---|
| David | niche + tone + display name (one message); later, Gate 1 verdicts and `active` trigger |
| `default` | registry row, stream directories, status flips, log lines |
| `writer` | stream bible (cast, identity blocks, style block, tone, categories), scripts |
| `researcher` | per-stream idea batches |
| `coder` | hero refs + panels/strips under `streams/<slug>/renders/`, seed-log rows with `stream` field |
| `sysop` | QA reports `process/qa-reports/<slug>/<prefix>-NNN.md`, hero/style sign-off |

---

## Cross-references

- Prompt assembly, rerolls, QA checklist: `process/image-pipeline.md` (§8 = multi-stream
  contract, implemented by t_0dbdb40a).
- Gate mechanics, verdict vocabulary, revision cap: `process/writing-approval-workflow.md`.
- Review packages and feedback routing: `process/interactive-design.md`.
- Roles: `process/agent-roster.md`. Script format: `scripts/template.md` (live for all
  streams).
- Registry: `streams/streams.md`. Shelved reference: `characters/characters.md`,
  `scripts/pilot-01..05.md`, `renders/hero-01.png`.
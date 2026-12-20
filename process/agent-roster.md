# Agent roster — Comic Forge pipeline

Owners for the 4-panel comic factory. Kanban board: `comics`. Every stage below has one
named owner profile and one durable artifact path under `/opt/data/projects/comic-forge/`.
Scratch workspaces are GC'd — workers copy final artifacts into the project tree before
completing their card.

## Roster (4 worker profiles + 1 human gate)

| Role | Profile | Hats worn |
|---|---|---|
| Coordinator | `default` | Chief of Staff: routes tickets, tracks gate state, keeps approval/delivery logs, reports to David |
| Idea & research | `researcher` | Gag-structure research, reference analysis |
| Script writer + character/visual designer | `writer` | Two hats: scripts, revisions, character bible, identity blocks |
| Image-gen operator | `coder` | ComfyUI workflows, render execution, seed log, strip assembly |
| QA / reviewer | `sysop` | Independent vision-check of renders; also keeps local ComfyUI healthy (side duty, not a stage) |

David (user) is **not** a worker. He is the approval gate (see §3). No role is invented
beyond these five profiles.

## Responsibilities, inputs, artifacts

### `default` — Coordinator
- Routes kanban cards, enforces stage order, chases gate decisions, notifies David.
- Consumes: kanban board state; worker completion summaries.
- Produces: `process/approval-log.md` (append-only gate record), `process/delivery-log.md`.

### `researcher` — Idea & research
- Consumes: David's theme requests; `research/fb-reference.png`-style reference pulls.
- Produces: `streams/<slug>/ideas/idea-batch-NNN.md` — 5–8 gag candidates per batch (per stream), each with setup/
  punchline sketch and why-it-lands note; reference analysis when visuals are involved.

### `writer` — Script writer + character/visual designer
- Consumes: `streams/<slug>/ideas/idea-batch-NNN.md`; `streams/<slug>/characters.md` (per-stream cast bible).
- Produces:
  - `streams/<slug>/scripts/<prefix>-NNN.md` — 4-panel script: per-panel visual description,
    dialogue, caption, gag beat. Header carries status: `DRAFT → APPROVED / REJECTED → RENDERED`.
  - `streams/<slug>/characters.md` — per-stream living cast bible; per character a fixed
    **identity block** (exact prompt text reused verbatim in every render) + hero-ref spec.
  - Revision rounds on reject (max 2 per script, per project constraints).

### `coder` — Image-gen operator
- Consumes: approved `streams/<slug>/scripts/<prefix>-NNN.md`; stream bible identity blocks
  (`streams/<slug>/characters.md`); `streams/<slug>/renders/hero/*.png` for consistency checks.
- Produces:
  - `workflows/*.json` — ComfyUI workflow definitions (FLUX.1-schnell, local only,
    http://local-comfyui:8188, per `local-media-studio` skill).
  - `streams/<slug>/renders/hero/<character>.png` — hero reference images.
  - `streams/<slug>/renders/panels/<prefix>-NNN/panel-1..4.png` — rendered panels.
  - `process/seed-log.jsonl` — seed, workflow, prompt hash + `stream` field per render (reproducibility; replaces the stale `renders/seed-log.md` reference).
  - `streams/<slug>/renders/strips/<prefix>-NNN.png` — assembled 4-panel strip (stitch script owned here).

### `sysop` — QA / reviewer
- Consumes: rendered panels + seed log; script and bible as ground truth.
- Produces: `process/qa-reports/<slug>/<prefix>-NNN.md` — vision-check per panel: character
  identity matches bible/hero ref, gag reads without script, no text/garble/artifacts,
  strip order correct. Verdict: `PASS` or `FAIL` with per-panel fix notes.
- Side duty: ComfyUI server health, disk space, retry/rollback of failed renders.
- Independence rule: QA is never done by the profile that wrote the script or ran the
  render (writer ≠ coder ≠ sysop).

## Pipeline stage map

| # | Stage | Owner | Artifact |
|---|-------|-------|----------|
| 1 | Idea batch | `researcher` | `streams/<slug>/ideas/idea-batch-NNN.md` |
| 2 | Script draft | `writer` | `streams/<slug>/scripts/<prefix>-NNN.md` |
| 3 | **David approval (GATE 1)** | David, recorded by `default` | status in `scripts/draft-NNN.md` + `process/approval-log.md` |
| 4 | Selection | David chooses, `default` records | `process/approval-log.md` (selected strip ids) |
| 5 | Hero refs + panel render | `coder` | `streams/<slug>/renders/hero/*.png`, `streams/<slug>/renders/panels/<prefix>-NNN/panel-*.png`, `process/seed-log.jsonl` |
| 6 | QA vision-check | `sysop` | `process/qa-reports/<slug>/<prefix>-NNN.md` |
| 7 | Assembled strip | `coder` | `streams/<slug>/renders/strips/<prefix>-NNN.png` |
| 8 | **Delivery (GATE 2)** | David accepts; `default` delivers & reports | `process/delivery-log.md` |

## David's approval touchpoints (the gate — explicit + reversible)

David is the only human in the loop. He is never assigned a kanban card.

1. **Gate 1 — script approval + selection.** After stage 2, `default` notifies David.
   He approves/rejects each draft and marks which approved scripts get rendered.
   - *Reject:* card returns to `writer` with David's notes; max 2 revision rounds, then
     the idea is dropped and `researcher` gets a fresh batch. No render happens without
     Gate 1.
   - Reversible: a rejected draft stays on disk with `REJECTED` status; nothing is deleted.
2. **Gate 2 — final strip acceptance.** After stage 7, `default` presents
   `streams/<slug>/renders/strips/<prefix>-NNN.png` to David.
   - *Accept:* `default` logs delivery in `process/delivery-log.md`; card chain closes.
   - *Reject:* routed by defect type — visual defect → `coder` re-renders affected panels
     (new seeds, logged) then re-QA; script/gag defect → back through Gate 1 revision
     rules. QA reports make the loop targeted, not a redo-from-zero.

Gate state is durable: every decision is appended to `process/approval-log.md` with
timestamp, decision, and reject reason, so any stage can be replayed or audited.

## Standing constraints (from project README)

- Local generation only: ComfyUI at http://local-comfyui:8188, FLUX.1-schnell. No cloud
  media APIs.
- Character consistency: fixed identity block per character in every prompt; hero refs;
  every render logged with seed.
- Max 2 revision rounds per script.
- All durable artifacts live under `/opt/data/projects/comic-forge/`.
# QA report — ai-tech heroes (vision QA by coder, image-pipeline.md §5)

Date: 2026-12-20 · ComfyUI FLUX.1-schnell, workflow `workflows/comic-panel-stream.json`.
Full attempt history: `process/seed-log.jsonl` (stream=ai-tech, strip=hero).

## ravi — PASS (seed 2026122001, render `streams/ai-tech/renders/hero/ravi.png`)
Identity match (lanky mid-30s, messy black hair, short beard, round glasses, oversized
gray hoodie) ✓ · one person ✓ · anatomy ✓ · no text/labels/watermarks ✓ · plain
light-gray background, full body head-to-toe ✓. Note: holds a laptop (identity block
says "usually holding a laptop or phone") — accepted by QA as identity-consistent.

## oz — PASS (seed 2026122003, render `streams/ai-tech/renders/hero/oz.png`)
Identity match (tall stoic 40s, shaved head, neat goatee, navy zip-up, dark trousers,
flat unimpressed eyes, arms at sides) ✓ · one person ✓ · anatomy ✓ · no text ✓ ·
full body head-to-toe on plain light-gray background ✓.

## tess — FAIL ×3, rerolls exhausted (§4 escalation) (render `streams/ai-tech/renders/hero/tess.png` = attempt 3) — SUPERSEDED, see re-render section below
- Attempt 1 (seed 2026122002): fail — framing cropped at upper thighs; non-neutral pose
  (hugging cushion + holding phone).
- Attempt 2 (seed 2026122004, changed action text: arms at sides, no props): fail —
  framing fixed (head-to-toe ✓) but props persist (pillow + phone).
- Attempt 3 (seed 2026122005, changed action text: standing completely still, holding
  nothing): fail — props still persist (pillow + phone). Identity otherwise correct
  (auburn messy bun, mustard cardigan, white tee), one person, anatomy ✓, no text ✓.

**Diagnosis:** Tess's identity block carries the prop clause "often hugging a cushion or
holding her phone to her chest like a pet" — text-only FLUX renders it as baked-in props
in every attempt regardless of the pose clause. Conflict between §2's "neutral standing
pose" hero recipe and the identity block wording. Coder cannot edit the bible (§8.7).

**Escalation options for David/coordinator:**
1. writer re-authors Tess's identity block prop clause (e.g. "often hugs a cushion" →
   removed or moved to a scene/wardrobe note), then re-render hero;
2. accept the prop-holding hero as canonical (props ARE part of her bible identity;
   §2 QA compares future panels against it — prop-carrying refs would mask prop drift);
3. skip Tess hero for now (she is not in pilot tech-01).

Note: failed attempt images were overwritten in place at the same path (§8.3 has no
attempt suffix); attempts are exactly reproducible from seed + prompt_sha + workflow (§3).

## tess — RE-RENDER PASS (seed 2026122019, render `streams/ai-tech/renders/hero/tess.png`) — 2026-12-20, task t_8fafec49

Re-render after David's option-A rework (commit a4df328) replaced the prop clause with the
new 28-word prop-free identity block — §4 escalation option 1 executed. New prompt cycle
(identity block changed → new recipe prompt; old-cycle seeds 2026122002/04/05 never reused).
Full attempt history: `process/seed-log.jsonl` (stream=ai-tech, strip=hero).

- Attempt 1 (seed 2026122018, §2 recipe prompt verbatim): fail — framing cropped at the
  hips (no legs/feet); everything else passed (identity ✓, NO props, no text, one person,
  style ✓). Reroll: changed action text (explicit full-body framing clause), new seed,
  negative ladder attempt 2.
- Attempt 2 (seed 2026122019): **PASS** — identity vs NEW block ✓ (curly auburn messy bun,
  wide friendly eyes, mustard-yellow cardigan over white tee, warm approachable expression,
  kind open posture) · **no baked props** (pillow/phone gone — hands relaxed at her sides) ·
  one person ✓ · anatomy ✓ · no text/labels/watermarks ✓ · plain light background ✓ ·
  full body head-to-toe in neutral standing pose ✓ · style ✓.

Observation (not a QA blocker): lower-body wardrobe (denim shorts, sneakers) is not
specified in the identity block; FLUX defaulted to neutral choices. If canonical lower-body
dress matters for panel consistency, writer can extend the block (≤60-word cap has room).

Tess hero is now canonical → cleared for tech-04 (pilot) once the scene block lands.

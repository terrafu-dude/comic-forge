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

## tess — FAIL ×3, rerolls exhausted (§4 escalation) (render `streams/ai-tech/renders/hero/tess.png` = attempt 3)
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
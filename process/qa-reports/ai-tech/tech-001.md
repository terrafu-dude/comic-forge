# QA report — tech-001 "Accurate" (ai-tech strip) — §4 ESCALATION: strip blocked

Date: 2026-12-20 · Renderer: coder · ComfyUI FLUX.1-schnell · workflow
`workflows/comic-panel-stream.json` · Scene block: `streams/ai-tech/scenes/tech-001.md`
(hash `sha256:ce8b9ed7…`, identical across all 12 attempts — scene continuity held).

**Verdict: all 4 panels FAIL after attempt 1 + 2 rerolls each (12 renders, §4 quota
exhausted). Strip is BLOCKED per §4 — not shipped.** Full attempt history with seeds,
prompt hashes and QA reasons: `process/seed-log.jsonl` (stream=ai-tech, strip=tech-001).
Current files at `streams/ai-tech/renders/panels/tech-001/panel-N.png` = attempt 3
(final attempt); earlier attempts are exactly reproducible from seed + prompt_sha.

## Per-panel summary (final-attempt failure reasons)

| Panel | Final seed | Fail reason (attempt 3) | Earlier attempts failed on |
|---|---|---|---|
| 1 (Oz typing, KI) | 2026122014 | laptop screen faces away (lid back to camera); Apple logo on lid; standing not seated | a1: letter "C" on mug, hair tuft · a2: screen not visible, mug absent |
| 2 (Oz examines suggestion, SHŌ) | 2026122015 | medium shot, not screen close-up; loading-dots card instead of composition window + chip | a1: "@ZTORING" watermark, wrong framing · a2: plain teal screen, not leaning in |
| 3 (Ravi leans in, TEN) | 2026122016 | Oz standing with surprised eyes; Ravi on far side; screen faces away | a1: gibberish glyphs on floating chips · a2: scrambled identities, two laptops, detached hand |
| 4 (sent email, KETSU) | 2026122017 | 3 characters (duplicated Ravi); readable "Sent" text; wide shot | a1: 3 characters + readable "Sent message" · a2: wide shot, standing poses |

What passed in final attempts where noted: panel 4 a2 passed identity/count/anatomy/
no-text but failed framing; panel 1 identity consistent across all attempts.

## Diagnosis (for coordinator/David)

1. **Screen-content beats are the core failure.** tech-01's gag is literally about
   on-screen text (draft line, autocomplete suggestion, "Sent"). The pipeline forbids
   text rendering (global guard §1 part 4; §5 item 4), so panels could only convey screen
   state abstractly — and FLUX schnell (4 steps, cfg 1.0) repeatedly either omitted the
   screen, turned the lid to camera, or hallucinated legible text/logos/watermarks anyway
   ("Sent", "@ZTORING", Apple logo, letter "C").
2. **Close-up composition ("screen fills the frame") is not obeyed** by text-only schnell
   in any attempt; it defaults to medium/wide room shots.
3. **Two-character interaction scrambles identity** (panel 3: traits cross-assigned,
   detached hands; panel 4: duplicated Ravi). Hero refs exist for Oz/Ravi but there is no
   reference conditioning (no IPAdapter — §6 audit), so text-only two-shots drift.

## Options

1. **Swap the pilot script** to one without on-screen-text dependency (tech-02..05 exist;
   pick a physically-staged gag) — cheapest path to a shippable strip.
2. **Pipeline upgrade** for screen-content scripts: reference conditioning (IPAdapter-Plus
   install — §6 flags it out of scope) and/or a stronger FLUX config (more steps / higher
   cfg / dev checkpoint) — needs coordinator sign-off, changes §1 frozen settings.
3. **Post-production text layer**: render abstract screen states, add literal lettering
   in an editor pass (outside this pipeline's scope; needs a tooling decision).
4. Accept best-of-failures as-is — NOT recommended: §4 forbids silently shipping failing
   panels, and every final attempt has a hard QA violation (text/logo/watermark/duplicate).

## Heroes (same run)

 ravi + oz heroes QA-passed; tess hero failed ×3 (identity-block prop clause vs neutral
 pose) — details + options in `process/qa-reports/ai-tech/hero.md`.
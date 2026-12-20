# QA report — tech-04 "The Update" (ai-tech strip) — §4 ESCALATION: P2–P4 blocked

Date: 2026-12-20 · Renderer: coder · ComfyUI FLUX.1-schnell · workflow
`workflows/comic-panel-stream.json` · Scene block: `streams/ai-tech/scenes/tech-04.md`
(hash `sha256:da0eecfc…`, identical across all 10 attempts — scene continuity held).
Pilot per option-A rework (t_7082ea25): tech-04 selected — physically-staged, zero
on-screen-text requirements. Ticket unblocked 2026-12-20 14:44 UTC.

**Verdict: P1 PASS (reroll 1). P2, P3, P4 FAIL after attempt 1 + 2 rerolls each —
§4 quota exhausted, strip BLOCKED per §4, not shipped.** 10 renders total, all logged
in `process/seed-log.jsonl` (stream=ai-tech, strip=tech-04) with seeds, prompt_sha
and QA reasons; prompts exactly reproducible from those hashes. Current files at
`streams/ai-tech/renders/panels/tech-04/panel-N.png` = final attempt of each panel;
P1's file = the PASS render.

## Per-panel history

| Panel | Attempts (seed → verdict) | Final-attempt fail reason |
|---|---|---|
| 1 (KI, asks speaker) | 2026122020 fail → **2026122024 PASS** | — a1: blanket missing, not facing speaker, Apple logo on lid. r1 fixed all three (blanket emphasis, blank-lid, facing action text) |
| 2 (SHŌ, frozen listening) | 2026122021 fail → 2026122025 fail → 2026122028 fail | broad open smile w/ teeth instead of serious frozen thin-lipped listening. r2 fixed everything else: first text-clean P2 (plain-wall wording + neg ladder 3 killed the hallucinated "TESS" frame + "@TheHoorat" watermark), speaker on side table, identity/anatomy/style PASS |
| 3 (TEN, defensive point) | 2026122022 fail → 2026122026 fail → 2026122029 fail | teeth-showing smile not angry frown; no throw blanket on shoulders; TWO raised index fingers instead of one; point not directed at speaker. Identity, one-speaker-on-table, no-text, style PASS |
| 4 (KETSU, punchline) | 2026122023 fail → 2026122027 fail → 2026122030 fail | punchline inverted — cheerful clasped-hands pleased pose, NO blanket (hooded requirement ignored in all 3). Speaker prominent + glowing foreground PASS, framing medium = accepted drift (writer advisory), identity/anatomy/no-text/style PASS |

## Diagnosis (for coordinator/David)

1. **The expression wall is the core failure.** Tess's identity block ends with
   "warm approachable expression" and FLUX schnell's default for any friendly female
   character is a smile. Result: Tess smiles in **10/10 renders** — including all three
   P2 attempts and both P3/P4 rerolls despite explicit action-text overrides ("lips
   pressed into a serious thin line", "angry defensive frown, mouth in a hard line",
   "tired eyelids, mouth in a flat resigned line"). The overrides were ignored at the
   model level, not just under-weighted. This is the same failure class as the prop
   clause (t_7082ea25): identity-block state wording fighting the panel's required
   state. The fix precedent there (move state out of the identity block) would require
   removing "warm approachable expression" — a bible edit (§8.7, writer) AND it trades
   against her QA-passed hero image, which renders with that warm expression.
   Coder cannot edit the bible; decision needed.
2. **Blanket persistence is action-text-strength-dependent.** P1's "wrapped snugly …
   draped over her shoulders and lap" held on reroll 1. P3's "slipping off her
   shoulders" and P4's "pulled up over her head like a hood" were dropped entirely in
   2 of 3 attempts each — schnell renders "blanket on lap" readily but not
   "blanket worn/hooded".
3. **Text hygiene is fixable via action text.** P2 r1 hallucinated a "TESS" picture
   frame + "@TheHoorat" watermark despite the global guard; r2's "plain cream wall
   behind her with no pictures or frames" + negative ladder 3 produced the first
   fully text-clean P2. Worth keeping as a technique for wall-heavy scenes.
4. **P1 passing proves the strip is stageable** when the beat doesn't fight the
   identity (P1 = casual ask, compatible with a friendly face). The blocked beats
   (frozen shock, defensive anger, defeated resignation) are all facial-expression
   beats — the one dimension schnell demonstrably will not bend on this character.

## Escalation options (decision: David)

- **(a) Writer removes "warm approachable expression" from Tess's identity block**
  (expression = state, not identity — same principle as the prop-clause fix,
  precedent a4df328), keeps hair/eyes/wardrobe, re-render P2–P4 with expressions
  staged in action text. Risk: schnell may still default to smiling without the
  clause as an anchor; hero-continuity question (hero rendered WITH the warm
  expression, QA-passed).
- **(b) Restage P2–P4 beats without facial-expression dependence** (pure option-A
  physical staging: body language + props). Weak alone — the hooded-blanket and
  pointing-at-speaker staging also failed to render reliably (diagnosis 2).
- **(c) Pipeline upgrade** — rejected by David 2026-12-20; listed for completeness.
- **(d) Shelve tech-04, pick another pilot.** No other script in the batch avoids
  the expression problem (t_7082ea25 audit: tech-02/03/05 additionally need
  legible on-screen text). Not recommended.

Coder recommendation: (a), with (b)'s physical staging folded into the reroll action
texts; P1's PASS render stays regardless.
# QA report — axolotl hero refs

Task: t_6f7f91f2 · Renderer: coder · Date: 2026-12-20 · Stack: ComfyUI 0.15.0,
FLUX.1-schnell, `workflows/comic-panel-stream.json`.
Recipe (§2 + §8.3): identity block verbatim (from `streams/axolotl/characters.md`,
parsed programmatically, never retyped) + neutral standing pose phrase + stream
style block + global guard. Rerolls per §4 (max 2, one change each, stricter
negative ladder, fresh seed every attempt).

## Mochi — `streams/axolotl/renders/hero/mochi.png` — PASS (reroll 0)

- Seed 2026122001 · prompt_sha sha256:c43790001852c744d1ea1a89bbb6165462baf0f9a2ea641451c9ca270064bf14
- Vision QA: single plump pastel-peach axolotl, round belly, six coral-pink
  feathery gills swept back, concentrated little pout, full body on plain light
  background, pellet stack + driftwood root present, no text, anatomy sane.
  Minor layout note: pellets and driftwood on opposite sides of figure (block
  says pellets tucked beside the root) — cosmetic, not a checklist failure.

## Sprout — `streams/axolotl/renders/hero/sprout.png` — PASS (reroll 2)

- Attempt 0 · seed 2026122002 · sha256:29207d98622ede9dd17e0c61d7aaa4fcc0e7e73736be3ba085ed589c4d2f5616
  · FAIL: tail carried multiple dark bands instead of one dark stripe; gills
  under-developed (pointed backward, not springing up).
- Attempt 1 (changed: seed) · seed 2026122008 · sha256:29207d98622ede9dd17e0c61d7aaa4fcc0e7e73736be3ba085ed589c4d2f5616
  · FAIL: gills fixed (mint, shoot-like) but tail still had two dark bands.
- Attempt 2 (changed: action text — added single-stripe + upward-gills emphasis)
  · seed 2026122009 · sha256:0cdf0c105f629fafddbe6b6bc068165271f3a55b55c3acd9904ff63e4be2a765
  · PASS: single lean pale-lavender axolotl, large eyes aimed upward, mint gills
    springing up, slender tail with one dark band near a dark tip, grey pebble
    present, no text, anatomy sane.
- Note: tail shows dark tip + one band; read as "one dark stripe" by vision QA.
  Flag for sysop independent review.

## Noodle — `streams/axolotl/renders/hero/noodle.png` — PASS with documented deviation (reroll 2)

- Attempt 0 · seed 2026122003 · sha256:f41fea9911523a34903aeed6e7a2c89253dbe1302aef99cde018cf90b45e9d85
  · FAIL: tail ended in a simple loop/hook, not the signature corkscrew curl;
    figure draped over a log instead of neutral pose.
- Attempt 1 (changed: seed) · seed 2026122010 · sha256:f41fea9911523a34903aeed6e7a2c89253dbe1302aef99cde018cf90b45e9d85
  · FAIL: forked two-pronged tail tip; "@noodle" watermark bottom-right.
- Attempt 2 (changed: action text — corkscrew emphasis + no-props) · seed
  2026122011 · sha256:2761a2b48a164f77fa5bf05d8e0c7008450d850c38c4bb0dc0140ae6d65623e3
  · PASS on §5 checklist: single long butter-yellow body, blush-pink feathery
    gills, sleepy eyes, contented smile, tail ending in a true corkscrew spiral,
    no text, anatomy sane. Reroll budget exhausted.
- **Documented deviation:** the figure stands on a driftwood log despite the
  plain-background recipe. Root cause: the identity block's own signature clause
  ("often mid-nap draped over driftwood") pulls the model toward driftwood in
  every attempt — a bible-vs-recipe tension, not a prompt error. §5 checklist
  does not include background plainness; hero's reference value (identity,
  palette, corkscrew signature) is intact. **For David/sysop:** accept the
  deviation, or ask writer to re-author the signature clause.

## Systemic finding (affects Sprout panels)

Sprout's identity block ends with `he calls "evidence."` — the QUOTED phrase
leaks into renders as lettering/watermarks ("evidence.", "@VIDENCE", "@noodle",
gibberish handles) across 4 of 5 Sprout-containing attempts. Coder cannot edit
identity blocks (§8.2). Recommend writer re-author without the quoted phrase,
or add an anti-lettering clause to the stream negative ladder.
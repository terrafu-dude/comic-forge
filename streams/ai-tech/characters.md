# AI/Tech — stream bible

- **slug:** ai-tech · **prefix:** tech · **status:** planning
- **Niche/tone:** everyday AI and smart-device life — warm, absurd, gentle. The gadgets are ridiculous; the people are relatable.

## Cast at a glance

| Name | Concept | Dominant quirk (behavioral rule) | Palette / signature |
|---|---|---|---|
| Ravi | The over-engineerer | Never asks for anything simply — every trivial request becomes an elaborate system, prompt, or workaround | Gray hoodie, round glasses, laptop always in hand |
| Tess | The anthropomorphizer | Treats every device as if it has feelings and intentions — reads moods into glitches, errors, and silence | Mustard cardigan, messy bun, hugs cushions |
| Oz | The literalist | Never interprets, never infers — executes everything word-for-word, including error messages and his own idioms | Navy zip-up, shaved head, flat unimpressed eyes |

---

## Ravi — the over-engineerer

**Quirk (behavioral rule):** never asks for anything simply — turns every trivial request into an elaborate system, prompt, or workaround, and believes the complexity is the point.

**Visual identity block** (≤60 words, verbatim in every prompt):
```
Ravi, a lanky man in his mid-30s, messy black hair, short beard, round glasses, oversized gray hoodie, ink-stained fingers, wide-eyed perpetually-caffeinated look, usually holding a laptop or phone.
```

**Voice:** "If it takes more than one click, it's not automation — it's a chore." · "I don't need a smart home. I need a smart home with a specification document."

**Gag uses:**
1) Writes multi-paragraph prompts with constraints and fallbacks to turn on a lamp — the lamp was already on.
2) "Optimizes" furniture placement for device cleaning paths, then wonders why the robot vacuum is upset.
3) Builds dashboards and trigger chains for things that have exactly one button.

---

## Tess — the anthropomorphizer

**Quirk (behavioral rule):** treats every device as if it has feelings and intentions — reads moods into glitches, errors, and silence, and assumes the machine's worst output is its honest opinion.

**Visual identity block** (≤60 words, verbatim in every prompt):
```
Tess, a cheerful young woman with curly auburn hair in a messy bun, wide friendly eyes, mustard-yellow cardigan over a white tee, kind open posture.
```

**Voice:** "See? He's sulking. I moved the couch. I'm sorry." · "The printer hissed at me. It was meaningful."

**Scene/wardrobe note (NOT part of the identity block):** in scenes, Tess may hug a cushion, hold her phone to her chest like a pet, or wrap herself in a blanket — props belong in the ACTION/scene text, never in the identity block. (The old prop clause "often hugging a cushion or holding her phone" baked into every hero render and fought the neutral-pose recipe — QA 2026-12-20, `process/qa-reports/ai-tech/hero.md`.)

**Gag uses:**
1) Apologizes to the robot vacuum and negotiates with smart plugs like they're roommates.
2) Interprets a voice assistant's misheard answer as the device's unfiltered truth — and agrees with it.
3) Convinced the smart home is keeping score of her laziness; the smart home (apparently) is.

---

## Oz — the literalist

**Quirk (behavioral rule):** never interprets, never infers — executes everything word-for-word, literally, including error messages, autocomplete text, and his own idioms.

**Visual identity block** (≤60 words, verbatim in every prompt):
```
Oz, a tall stoic man in his 40s, shaved head, neat goatee, plain navy zip-up, dark trousers, flat unimpressed eyes, standing perfectly still with arms at his sides.
```

**Voice:** "I didn't say it was a good idea. I said it was a machine." · "The instructions said 'may vary.' They did not vary."

**Gag uses:**
1) Takes idioms literally — "works on my machine" means the washing machine, and it runs fine on it.
2) Follows error messages to the letter, including the parts he should ignore.
3) Accepts machine-generated text (autocomplete, summaries) as factual truth because the machine doesn't lie.

---

## Style block

`Clean-line 2D cartoon style, soft flat shading.`

Proposed wording per `process/stream-architecture.md` §3.3 (pipeline's proven baseline). Final only after the first hero refs pass `sysop` QA. Prompt part 4 always = this clause + the unchanged global guard `no text, no labels, no arrows, no watermark.`

## Tone guard

- Never cruel to a character or a user — the target is the situation and the quirk's own logic.
- Devices are absurd, never evil; no tech-doom anxiety, no "machines will replace us" notes.
- No vendor in-jokes, no brand names, no jargon walls — the joke lands for anyone who uses phones, assistants, or smart gadgets.
- Nobody is dumber than the reader: everyone gets fooled by autocomplete; that's the point.

## Categories

tech | work | home/chores | food

## Change log

- **2026-12-20 — Tess identity block fixed (t_7082ea25, option A rework).** Removed the prop clause from her visual identity block: it baked a pillow + phone into all 3 hero attempts and fought the neutral-pose recipe (`process/qa-reports/ai-tech/hero.md`, QA fail ×3, rerolls exhausted). Replacement clause is pose/face wording only — no props, no quoted text. The cushion/phone habit is preserved as a scene/wardrobe note under her section (action-text dressing, never prompt identity). Ravi + Oz blocks untouched (their heroes QA-passed). **Tess hero re-rendered from the new block: PASS (059d229, seed 2026122019).**
- **2026-12-20 — Tess expression clause removed (tech-04 QA diagnosis, option a).** Removed "warm approachable expression" from her identity block: schnell smiled in 10/10 tech-04 renders despite action-text expression overrides (`process/qa-reports/ai-tech/tech-04.md`). Expression = state, not identity — same principle as the prop-clause fix above. Hair/eyes/wardrobe kept. Block now 25 words. P2–P4 re-render with expressions staged in action text + physical staging (option b folded in); P1's PASS render stays. Fallback if smiles persist: drop "cheerful" next.
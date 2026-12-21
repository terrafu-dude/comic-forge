# Axolotl — stream bible

Task: t_3e83edec · Status: DELIVERED (GATE 1 pending — nothing renders) · Upstream: `process/stream-architecture.md` §3.1/§5.3, `research/gag-structures.md`.

**Changelog:** 2026-12-20 (t_8afe2297, rework option A) — Sprout identity block reworded: removed the quoted phrase `he calls "evidence."` → `he keeps close, revering it as a sacred relic.` Cause: axo-005 render QA (`process/qa-reports/axolotl/axo-005.md`) — quoted text in identity blocks leaks into renders as lettering ("evidence.", "@VIDENCE" watermarks, 4 of 9 Sprout attempts). Standing rule added to `process/stream-architecture.md` §3.2: NO quoted text in any identity block. Sprout hero ref must be re-rendered with the corrected block (old hero was rendered pre-fix).

- **slug:** axolotl · **prefix:** axo · **status:** planning
- **Niche/tone:** axolotl tank life as a small town — cute, gentle, slapstick-adjacent. The aquascape is the neighborhood: driftwood skyline, pellet economy, filter-current weather.

**Stream-wide anatomy canon:** every axolotl here has external feathery gills, stubby limbs, and regenerates anything it loses (gills, tail tips, plumes — never the plot). Identity blocks below carry this canon per character.

**Block note for `coder`:** identity blocks are character-only (no style clause) — the stream style block is appended at prompt assembly per `process/stream-architecture.md` §3.3.

## Cast at a glance

| Name | Concept | Dominant quirk (behavioral rule) | Palette / signature |
|---|---|---|---|
| **Mochi** | The pellet economist | Treats every pellet as an economic event — counts, rations, stores, trades; any supply shock becomes a crisis she answers with a new policy, never a simpler fix | Pastel peach · pellet stacks, counting pout |
| **Sprout** | The surface mythologist | Convinced the Surface (above the waterline) is a myth; investigates every "surface evidence" with total seriousness and always re-files it as tank lore | Pale lavender, mint gills · pebble shrines, upward gaze |
| **Noodle** | The regenerator | Regrows anything he loses, always slightly oversized or off-spec; tries to play it cool, is mortified by standing out, secretly loves the novelty | Butter yellow, blush gills · corkscrew tail curl, permanent smile |

Distinctness check: **counting/storing** (Mochi) vs **denying/re-filing** (Sprout) vs **regrowing/playing-cool** (Noodle) — no two dominant traits overlap.

---

## Mochi — the pellet economist

**Concept:** A plump axolotl who runs the tank's only economy: pellets in, pellets out, reserves sacred.

**Quirk (behavioral rule):** *Mochi treats every pellet as an economic event — she counts, rations, stores, and trades them. When the pellet supply is disrupted, her response is always a newer, bigger policy, never a simpler fix.*

**Visual identity block** (≤60 words, verbatim in every prompt):

```
Mochi, a plump pastel-peach axolotl with a round belly and wide gentle face, six feathery coral-pink external gills swept back, stubby limbs, a permanently concentrated little pout. She regrows anything she loses — rarely needed, because she counts everything. Signature: a neat stack of sinking pellets tucked beside her driftwood root.
```

**Voice:** "Everything in this tank is an investment. Even the naps. Especially the naps." · "I don't panic. I re-evaluate."

**Gag uses:**
1) **Pellet economy** — counts, rations, and stores every pellet; feeding day is market day, and any supply shock becomes a policy response. *(drives axo-001)*
2) **Disaster economics** — when the current dies or cleaning day comes, she opens "emergency reserves" and re-prices the whole tank overnight. *(axo-004)*
3) **Appraisal gag** — appraises everything new (regrowth, redecorated driftwood, plumes) and assigns it a pellet price that is always exactly as funny as the situation deserves. *(axo-002, axo-003)*

## Sprout — the surface mythologist

**Concept:** A lean, earnest axolotl who has dedicated his life to proving the Surface does not exist.

**Quirk (behavioral rule):** *Sprout is convinced the Surface (above the waterline) is a myth invented by fish. He investigates every piece of "surface evidence" — light, reflections, the waterline itself — with total seriousness, then always re-files it as tank lore.*

**Visual identity block** (≤60 words, verbatim in every prompt):

```
Sprout, a lean pale-lavender axolotl with large earnest eyes always aimed upward at the waterline, mint-tipped external gills springing up like fresh shoots, stubby limbs, slender tail with one dark stripe. He regenerates anything he loses, which he considers divine proof. Signature: a smooth grey pebble he keeps close, revering it as a sacred relic.
```

**Voice:** "The Surface is a myth. The light up there is just the tank showing off." · "Every myth begins as somebody's first question. Mine is: why is the ceiling wet?"

**Gag uses:**
1) **Surface mythology** — treats the waterline, reflections, and filter bubbles as legend; builds pebble shrines to "evidence" and debunks everything into tank lore. *(drives axo-005)*
2) **Omen reading** — reads every tank event as a divine message: cleaning = "the gods redecorated"; a tilted branch = "the branch has moved; so have we." *(axo-004)*
3) **Zealous claimant** — consecrates territory with ceremonies and shrines, then is immediately out-competed by whoever was already napping there. *(axo-002)*

## Noodle — the regenerator

**Concept:** A long, drowsy axolotl whose body keeps surprise-boxing him: everything he loses grows back, usually wrong in a cute way.

**Quirk (behavioral rule):** *Noodle regrows anything he loses — and he loses things by being enthusiastic — but every regrowth comes back slightly oversized or off-spec. He tries to play it cool, is mortified by standing out, and secretly loves the novelty.*

**Visual identity block** (≤60 words, verbatim in every prompt):

```
Noodle, a long butter-yellow axolotl with a soft noodle-straight body, blush-pink feathery external gills, sleepy half-lidded eyes, stubby limbs, and a tail ending in a lazy corkscrew curl. He regenerates anything, usually oversized. Signature: a permanent contented smile, often mid-nap draped over driftwood.
```

**Voice:** "Napping is my full-time job, and I am extremely busy." · "It grew back. It always grows back. Usually bigger. That's the problem."

**Gag uses:**
1) **Regrowth runs** — loses a gill or tail bit, regrows it oversized/off-spec, and deals with the embarrassment of standing out. *(drives axo-003)*
2) **Nap draping** — falls asleep in impossible places (driftwood top, cave mouth, on a pellet pile), settling disputes by being asleep somewhere first. *(axo-002)*
3) **Useless-but-perfect** — his odd anatomy (curl, plume) fails at its intended job and accidentally succeeds at another (hooking pellets, fanning snacks closer). *(axo-003)*

---

## Dynamics — where the gags come from

**Mochi × Sprout — economist vs mystic.** Sprout's myths need funding ("the expedition requires supplies"); Mochi prices the expedition. His shrines are her overhead; her ledgers are his scripture. Every object has a price (Mochi), a meaning (Sprout), and a nap spot (Noodle) — the twist usually belongs to whichever of the three is ignored.

**Mochi × Noodle — ledger vs loss.** She keeps entry on his regrowths as renewable assets; he keeps losing things near her inventory. Her appraisals are always accurate and always mortifying.

**Sprout × Noodle — miracle vs muffling.** Sprout reads Noodle's regrowths as surface-miracle evidence; Noodle just wants to be left alone mid-regrowth. Sprout's awe is the only thing that makes Noodle's plumes feel less ridiculous — which embarrasses Noodle more.

**The trio — three engines, one tank.** Cleaning day, feeding day, driftwood disputes: economy, myth, and rest collide, and the outcome belongs to none of them.

## Style block

`Soft pastel 2D cartoon style, gentle rounded shapes, flat shading, calm aquarium-light palette.`

(Proposed wording per `process/stream-architecture.md` §3.3; final only after the first hero refs pass QA. Appended at prompt assembly with the unchanged global guard `no text, no labels, no arrows, no watermark.`)

## Tone guard

- Cute first; **any menace is gentle**. The tank is always safe: "disasters" (cleaning, the stilling current) are dramatic but never harmful or frightening.
- No cruelty to characters — the target is the situation and each quirk's own logic. Mochi's ledgers, Sprout's myths, and Noodle's plumes are all presented affectionately.
- Regrowth is silly, never gross; no body-horror framing, no pain.
- The world outside the tank (light, the giant feeder, the waterline) is never shown as a threat — only as weather and lore.
- No real-world pet-care horror: no water-quality danger, no predator fish, no neglect imagery.

## Categories

`pellets, territory, currents, cleaning-day, surface-lore, naps`

(Used by idea entries per `process/writing-approval-workflow.md` §Stage 1 and script metadata "Situation category".)

## Casting & prompt notes (for tickets downstream)

- **Category coverage:** pellets ✓ (Mochi), territory ✓ (Sprout, Noodle), currents ✓ (all), cleaning-day ✓ (all), surface-lore ✓ (Sprout), naps ✓ (Noodle).
- **Cast size per strip:** 1–2 characters; trio only for group scenes (disputes, cleaning day).
- **Hero refs for `coder`:** render each character once, neutral pose, plain background → `streams/axolotl/renders/hero/<name>.png`, identity block verbatim + the stream style block. QA against this bible (`sysop`).
- **Names in prompts:** first names only, exactly as in the blocks.
- **Nothing renders until GATE 1** on a script flips this stream to `active` (registry rule §1.1).
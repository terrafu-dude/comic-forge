# Script spooky-001 — "Nightlight"

STATUS: DRAFT

- **Stream:** spooky (Spooky (light))
- **Situation category:** night-time
- **Characters used:** Barnaby
- **Pattern:** soft punchline
- **Scene block:** A narrow old-house hallway at night; warm light leaks from under a closed door at the end; a small console table with an unlit brass lamp stands along the wall.
- **Two-sentence pitch:** Barnaby the ghost waves at the door all evening, but nobody on the other side notices him. Ignored, he gives himself a permanent job: becoming the hallway nightlight, so he's always seen.
- **Punchline (written first):** Barnaby, ignored, turns himself into the house's nightlight — glowing softly inside the lampshade, he's finally a fixture everyone sees, even when nobody's looking.
- **Target audience:** general adult readers; joke lands with zero setup knowledge — no in-jokes, no continuity, no pop culture

---

### Panel 1 — KI (premise)
- **Scene/setting:** Dark hallway at night, medium shot; this framing is kept for panels 1–3.
- **Characters present:** Barnaby
- **Action (what is SEEN):** Barnaby floats in the dim hallway, one stubby arm raised in a small wave toward the closed door; warm light leaks from under the door. His purple scarf drifts.
- **Dialogue:**
  - Barnaby: "Hello? Out here? I'm definitely here."
- **Gag beat:** ki — premise: he wants to be seen; the glowing door crack is the audience he keeps missing.

### Panel 2 — SHŌ (development)
- **Scene/setting:** Same hallway, one step closer to the door.
- **Characters present:** Barnaby
- **Action (what is SEEN):** Barnaby hovers directly in front of the door, tilting his whole round body toward it. A shadow passes under the door — someone walks right past him. His wave does not change.
- **Dialogue:**
  - Barnaby: "I'm waving. Literally. Right now."
- **Gag beat:** shō — the attempt escalates; the passing shadow confirms he is being ignored, shown visually, not heard.

### Panel 3 — TEN (idea beat)
- **Scene/setting:** Same hallway, same framing.
- **Characters present:** Barnaby
- **Action (what is SEEN):** Barnaby looks from the unlit brass lamp on the console table to his own translucent, glowing body. A small cartoon lightbulb appears above his head. He looks back at the lamp, then down at himself, and nods slowly.
- **Dialogue:** *(silent panel — timing beat)*
- **Gag beat:** ten — misdirect held: the reader expects a big spooky trick; instead he gets an idea.

### Panel 4 — KETSU (payoff)
- **Scene/setting:** Close-up on the console table, new angle; the hallway now glows softly.
- **Characters present:** Barnaby
- **Action (what is SEEN):** Barnaby sits inside the lampshade, glowing gently through the fabric, eyes happily half-closed, scarf tucked. The hallway is warm and lit; the door stands open a crack, spilling light onto the floor.
- **Dialogue:**
  - OFF-SCREEN VOICE: "Oh good — a nightlight."
- **Gag beat:** ketsu — the payoff lands visually: the forgotten ghost solved forgetting by becoming a permanent, useful, always-seen fixture. No explanation line — the glow and the open door say it.

---

## Pre-flight audit
- [x] Twist exists; P4 cannot move earlier — the lamp idea needs P1–P3's ignored waves to land.
- [x] Twist not in P2; delete P3–P4 and the strip is just a sad ghost waving.
- [x] No explanation lines in P4 — the off-screen line is the payoff, not an explanation.
- [x] 3 dialogue lines, 15 words total; ≤2 bubbles and ≤15 words in every panel.
- [x] 1 character; premise works in isolation.
- [x] P4 composition differs: close-up on the lamp vs. the hallway medium of P1–P3.
- [x] Every action line renderable — no internals, no sound-only info (the ignoring is shown by the passing shadow).
- [x] Gag derives from Barnaby's behavioral rule: ignored → find a gentle way back into sight (here: become the light everyone looks at).

**Audit:** 3 dialogue lines · 15 words · 1 character (Barnaby) · silent P3 · soft punchline lands in P4 · gag from Barnaby's rule.

---

## FLUX handoff (for coder)
- Identity block: copy verbatim from `streams/spooky/characters.md` (Barnaby). One character in-panel, one block.
- Scene block: reuse the front-matter scene block verbatim across all 4 panels.
- Prompt part 4: the spooky stream style block + global guard `no text, no labels, no arrows, no watermark.`
- On-screen text: none in this strip.
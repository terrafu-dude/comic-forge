# Script spooky-004 — "Room Two"

STATUS: DRAFT

- **Stream:** spooky (Spooky (light))
- **Situation category:** home/chores
- **Characters used:** Polly
- **Pattern:** soft punchline
- **Scene block:** The parlor of an old fixer-upper haunted house at dusk: peeling wallpaper, a crooked picture frame, a sagging chandelier, dust in the air, warm light from the open front door.
- **Two-sentence pitch:** Polly the tidy poltergeist takes on a crumbling fixer-upper haunted house, one sparkling room at a time. The house keeps breaking as fast as she cleans — so she calmly moves on to room two.
- **Punchline (written first):** The old house crumbles as quickly as Polly tidies it; unbothered, she floats into the next dusty room and announces "Room two" — the haunting is an endless to-do list, and she's happy.
- **Target audience:** general adult readers; joke lands with zero setup knowledge — no in-jokes, no continuity, no pop culture

---

### Panel 1 — KI (premise)
- **Scene/setting:** Crumbling parlor, wide interior shot; this framing is kept for panels 1–3.
- **Characters present:** Polly
- **Action (what is SEEN):** The parlor is crumbling: peeling wallpaper, a crooked frame, a sagging chandelier, dust in the air. Polly floats in through the open front door, feather duster in hand, eyes bright with determination.
- **Dialogue:**
  - Polly: "A fixer-upper! My favorite kind of haunting."
- **Gag beat:** ki — premise: the relatable fixer-upper situation, spooky-trimmed; Polly's delight sets up the endless job.

### Panel 2 — SHŌ (development)
- **Scene/setting:** Same parlor, mid-shot.
- **Characters present:** Polly
- **Action (what is SEEN):** Polly tidies in a blur: dust bunnies roll themselves into a dustpan, the crooked frame straightens on the wall, the wallpaper smooths under her floating hand. Motion lines and sparkles everywhere.
- **Dialogue:** *(silent panel — timing beat)*
- **Gag beat:** shō — the tidy poltergeist at work; the pattern (she fixes things) is set without words.

### Panel 3 — TEN (conflict)
- **Scene/setting:** Same parlor, now sparkling — same framing.
- **Characters present:** Polly
- **Action (what is SEEN):** The room gleams — but behind Polly the house keeps going: a shingle slides off the roof past the window, a beam sags lower, a loose brick plops onto the floor. Polly doesn't notice; she keeps polishing the mantel.
- **Dialogue:** *(silent panel — timing beat)*
- **Gag beat:** ten — the conflict: the house decays as fast as she cleans; the reader waits for her to notice or give up. She does neither.

### Panel 4 — KETSU (payoff)
- **Scene/setting:** New angle: wide shot from the hallway, the parlor doorway on the left.
- **Characters present:** Polly
- **Action (what is SEEN):** The sparkling parlor glows behind her; Polly floats through the next doorway into a dark, dusty room, doily in hand, already scanning the mess. The loose brick from P3 lies forgotten on the parlor floor.
- **Dialogue:**
  - Polly: "Room two."
- **Gag beat:** ketsu — the payoff: no victory, no despair — just the next room on an endless list. The deadpan two-word line IS the punchline; nothing explains it.

---

## Pre-flight audit
- [x] Twist exists; P4 cannot move earlier — "Room two" needs the fixing-then-decaying pattern to land first.
- [x] Twist not in P2; delete P3–P4 and it's just a ghost cleaning.
- [x] No explanation lines in P4.
- [x] 2 dialogue lines, 9 words total; ≤2 bubbles and ≤15 words in every panel.
- [x] 1 character; premise works in isolation.
- [x] P4 composition differs: hallway wide with two doorways vs. the parlor medium of P1–P3.
- [x] Every action line renderable — no internals, no sound-only info (the decay is shown: shingle, beam, brick).
- [x] Gag derives from Polly's behavioral rule: anything out of place goes back where it belongs — room by room, forever, happily.

**Audit:** 2 dialogue lines · 9 words · 1 character (Polly) · soft punchline lands in P4 · gag from Polly's rule.

---

## FLUX handoff (for coder)
- Identity block: copy verbatim from `streams/spooky/characters.md` (Polly). One character in-panel, one block.
- Scene block: reuse the front-matter scene block verbatim across all 4 panels; P4 extends it with the hallway and the next dusty room.
- Prompt part 4: the spooky stream style block + global guard `no text, no labels, no arrows, no watermark.`
- On-screen text: none in this strip.
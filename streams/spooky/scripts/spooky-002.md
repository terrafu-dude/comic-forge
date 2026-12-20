# Script spooky-002 — "Hold Still"

STATUS: DRAFT

- **Stream:** spooky (Spooky (light))
- **Situation category:** home/chores
- **Characters used:** Polly
- **Pattern:** misdirect (hard punchline)
- **Scene block:** A dusty old study: tall crooked bookshelves, a writing desk with a stained teacup, a crooked picture frame on the wall, cobwebs in the corners, dusty late-afternoon light.
- **Two-sentence pitch:** In a dusty old study, objects lift, rattle, and swirl — it looks like a full poltergeist rampage. The reveal: it's Polly tidying, and she's found one crooked candlestick she can't leave alone.
- **Punchline (written first):** What looked like a terrifying haunting is aggressive cleaning — and when the room is perfect, Polly spots one last crooked candlestick and whispers "one more": the tidy poltergeist never rests.
- **Target audience:** general adult readers; joke lands with zero setup knowledge — no in-jokes, no continuity, no pop culture

---

### Panel 1 — KI (premise)
- **Scene/setting:** Dusty study, medium shot from the doorway; this framing is kept for panels 1–3.
- **Characters present:** Polly
- **Action (what is SEEN):** Polly floats in the doorway, taking in the mess: tilted books, a stained teacup, a crooked picture frame, cobwebs. Her eyes go wide with horror; her tiny hands clutch her apron.
- **Dialogue:**
  - Polly: "Oh. Oh no. Everything is… everywhere."
- **Gag beat:** ki — premise: her horror is the mess, not anything spooky; the reader is already on her side.

### Panel 2 — SHŌ (development)
- **Scene/setting:** Same study, dramatic low angle, light dimmed.
- **Characters present:** Polly
- **Action (what is SEEN):** Books lift off the shelves and hover in a loose ring; the teacup rattles on the desk; the picture frame trembles on the wall. Polly's face is set in pure determination. Classic poltergeist-rampage geometry.
- **Dialogue:**
  - Polly: "You. All of you. Hold still."
- **Gag beat:** shō — misdirect loads: the line reads like a haunting threat; it's actually a tidying warning.

### Panel 3 — TEN (misdirect peak)
- **Scene/setting:** Same study, same low angle, more motion.
- **Characters present:** Polly
- **Action (what is SEEN):** Full motion: drawers slide open, papers swirl in a vortex around Polly, a chair slides across the floor. Everything in the room is airborne at once. The reader is certain: this is a haunting.
- **Dialogue:** *(silent panel — timing beat)*
- **Gag beat:** ten — the reader thinks they know the ending (scary poltergeist); silence holds the misdirect.

### Panel 4 — KETSU (surprise reveal)
- **Scene/setting:** Same study, new composition: calm, wide, symmetrical, warm light.
- **Characters present:** Polly
- **Action (what is SEEN):** The study is immaculate: books lined up in rainbow order, desk spotless, frame straight, a small bow on the teapot, zero dust. Polly floats proudly, hands on hips — then her eyes lock on one last slightly crooked candlestick. Her eye twitches. One finger rises toward it.
- **Dialogue:**
  - Polly: "…One more."
- **Gag beat:** ketsu — the reveal: the "rampage" was cleaning all along, and the punch is the compulsion — one crooked item means the evening isn't over. No explanation line; the twitch and the finger say it.

---

## Pre-flight audit
- [x] Twist exists; P4 cannot move earlier — the immaculate-room reveal needs the "rampage" buildup to misdirect against.
- [x] Twist not in P2; delete P3–P4 and it's just a ghost in a messy room.
- [x] No explanation lines in P4.
- [x] 3 dialogue lines, 14 words total; ≤2 bubbles and ≤15 words in every panel.
- [x] 1 character; premise works in isolation.
- [x] P4 composition differs: calm wide symmetrical vs. the dim low-angle of P2–P3.
- [x] Every action line renderable — no internals, no sound-only info.
- [x] Gag derives from Polly's behavioral rule: anything out of place must go back — immediately, floating included; one crooked item = "one more."

**Audit:** 3 dialogue lines · 14 words · 1 character (Polly) · silent P3 · hard misdirect reveals in P4 · gag from Polly's rule.

---

## FLUX handoff (for coder)
- Identity block: copy verbatim from `streams/spooky/characters.md` (Polly). One character in-panel, one block.
- Scene block: reuse the front-matter scene block verbatim across all 4 panels; P2–P3 may dim the light per the action lines, P4 restores warm light.
- Prompt part 4: the spooky stream style block + global guard `no text, no labels, no arrows, no watermark.`
- On-screen text: none in this strip.
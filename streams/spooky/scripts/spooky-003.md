# Script spooky-003 — "Exit Interview"

STATUS: DRAFT

- **Stream:** spooky (Spooky (light))
- **Situation category:** afterlife
- **Characters used:** Mort
- **Pattern:** misdirect (hard punchline)
- **Scene block:** A cozy misty afterlife office: a small wooden desk with a candle, two facing chairs, warm lantern glow drifting through soft fog.
- **Two-sentence pitch:** Mort the reaper conducts a gentle exit interview with an unseen soul, rating the transition like a customer experience. The soul's one complaint — the scythe is very tall — is escalated with total corporate sincerity.
- **Punchline (written first):** The reaper treats death as gentle customer service: the soul's trivial complaint (scythe too tall) lands on a clipboard as a formal action item, "escalated," with a follow-up already scheduled.
- **Target audience:** general adult readers; joke lands with zero setup knowledge — no in-jokes, no continuity, no pop culture

---

### Panel 1 — KI (premise)
- **Scene/setting:** Cozy misty office, medium shot; this framing is kept for panels 1–3.
- **Characters present:** Mort
- **Action (what is SEEN):** Mort sits at the small desk with a clipboard, gesturing warmly at the empty chair across from him. A candle burns; fog drifts under the door. Nothing sharp, nothing scary.
- **Dialogue:**
  - Mort: "Please, sit. This is just a quick chat before… onward."
- **Gag beat:** ki — premise: a reaper, but it's an office; the empty chair plants the unseen guest.

### Panel 2 — SHŌ (development)
- **Scene/setting:** Same office, over-the-shoulder view of the clipboard.
- **Characters present:** Mort
- **Action (what is SEEN):** Mort reads from the clipboard, quill pen ready. The empty chair's cushion dents slightly, as if someone invisible is sitting in it. Mort nods along, writing.
- **Dialogue:**
  - Mort: "Rate your arrival experience, one to ten?"
  - OFF-SCREEN VOICE: "Six. The fog was very thick."
- **Gag beat:** shō — the interview format is established; the dented cushion sells the invisible guest without adding a character.

### Panel 3 — TEN (misdirect peak)
- **Scene/setting:** Same office, same framing, tighter on Mort's kind face.
- **Characters present:** Mort
- **Action (what is SEEN):** Mort leans forward, serious but gentle — the one big question. The candle flame bends toward him. The chair stays dented, waiting for the answer.
- **Dialogue:**
  - Mort: "And the reaping itself — anything we could improve?"
  - OFF-SCREEN VOICE: "The scythe. It's… very tall."
- **Gag beat:** ten — the reader expects a profound final complaint; it's a height complaint. Misdirect peaks.

### Panel 4 — KETSU (surprise reveal)
- **Scene/setting:** Close-up on the clipboard, new angle; Mort small at the edge of frame.
- **Characters present:** Mort
- **Action (what is SEEN):** Close-up of the clipboard in neat handwriting: "FEEDBACK: scythe too tall — ACTION: order shorter scythe — FOLLOW UP: soon." At the frame edge, Mort measures his old tall scythe with a tape measure, determined little expression.
- **Dialogue:**
  - Mort: "This has been escalated."
- **Gag beat:** ketsu — the punch: death is customer service, and the trivial complaint gets full corporate sincerity. No explanation line — the clipboard says it.

---

## Pre-flight audit
- [x] Twist exists; P4 cannot move earlier — the escalation needs the interview setup and the complaint to land first.
- [x] Twist not in P2; delete P3–P4 and it's just a reaper with paperwork.
- [x] No explanation lines in P4.
- [x] 6 dialogue lines, 40 words total; ≤2 bubbles and ≤15 words in every panel (P2: 13, P3: 13).
- [x] 1 on-panel character; the soul is an off-screen voice + a dented cushion — no new on-panel characters.
- [x] P4 composition differs: clipboard close-up vs. the office medium of P1–P3.
- [x] Every action line renderable — the invisible guest is shown (dented cushion), not described.
- [x] Gag derives from Mort's behavioral rule: every moment is a review cycle; feedback is always taken seriously and escalated.

**Audit:** 6 dialogue lines · 40 words · 1 on-panel character (Mort) + off-screen voice · hard misdirect reveals in P4 · gag from Mort's rule.

---

## FLUX handoff (for coder)
- Identity block: copy verbatim from `streams/spooky/characters.md` (Mort). One character in-panel, one block.
- Scene block: reuse the front-matter scene block verbatim across all 4 panels.
- Prompt part 4: the spooky stream style block + global guard `no text, no labels, no arrows, no watermark.`
- On-screen text: P4 clipboard note must be quoted exactly as it appears in the action line (render or overlay).
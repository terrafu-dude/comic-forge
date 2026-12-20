# Comic Forge — 4-Panel Script Template (ticket D)

Task: t_950d204d · Input: `characters/characters.md` (verbatim), `research/gag-structures.md` (panel anatomy §1–§8).
Every script here feeds an automated render pipeline: **action lines describe only what is SEEN**; everything else lives in a bubble.

---

## 0. Hard rules (acceptance gates)

1. Exactly **4 panels**. One punchline, landing in panel 4 (or panel 3 twist + panel 4 reaction — see §3 patterns).
2. **≤6 dialogue lines total**, ≤2 bubbles per panel, ≤15 words per panel, ≤60 words total. One silent panel is allowed and often good (timing device, gag-structures §5).
3. **Only characters from the strip's stream bible** (`streams/<slug>/characters.md`), **1–2 per strip** (trio only for group scenes). Never another stream's cast. Offscreen voices allowed; no new on-panel characters beyond the stream cast.
4. **Action lines are renderable**: what the camera sees — poses, props, screen content, expressions. No "they think…", no backstory, no smell/sound-only info.
5. **No in-jokes or pop-culture references.** The premise MAY be niche-specific (that's the stream's point), but the joke must land for anyone who lives in that niche: no vendor in-jokes, no jargon walls, no continuity knowledge required.
6. Panels 1–3 visually consistent (same room, same framing); **change composition in panel 4** (close-up, wider, or new angle) so the punch reads as the punch.
7. Write the **punchline first**, then work backwards (gag-structures §8, unanimous sources).
8. Never explain the joke in P4. Delete any "See, because…" line. Show aftermath and stop.
9. Tone guard: the target is the situation and the quirk's own logic — never cruelty to a character.

---

## 1. Metadata header (fill in before panels)

```markdown
# Script <ID> — <Title>
- **Stream:** <slug> (<display name>)
- **Situation category:** <from the stream bible §Categories>
- **Characters used:** <1–2 names from the stream bible>
- **Pattern:** classic rule-of-three | misdirect (hard punchline) | soft punchline | escalation | misunderstanding | tiny rebellion | slice-of-life
- **Two-sentence pitch:** <the strip said in two lines; if you can't, the premise is too complex>
- **Punchline (written first):** <the final beat, stated plainly>
- **Target audience:** general adult readers; joke lands with zero setup knowledge — no in-jokes, no continuity, no pop culture
```

---

## 2. Panel block format (repeat 4×)

```markdown
### Panel <N> — <beat marker>
- **Scene/setting:** <one line: where, when, framing>
- **Characters present:** <names>
- **Action (what is SEEN):** <renderable description — poses, props, expressions, on-screen text. No internals.>
- **Dialogue:**
  - NAME: "<line>"   (≤15 words per panel total, ≤2 bubbles)
- **Caption:** <optional, rarely needed>
- **Gag beat:** <one line: ki (setup) / shō (development) / ten (twist) / ketsu (conclusion), or the panel's job — e.g. "misdirect: reader thinks X">
```

Beat-marker reference (gag-structures §1, §3):
- **KI** premise / normal situation — no introductions, no backstory.
- **SHŌ** development — pattern set or conflict builds.
- **TEN** twist — the break. In hard-punchline strips this is the misdirect that makes the reader confident they know the ending.
- **KETSU** conclusion — the surprise, or the reaction shot that licenses the laugh.

---

## 3. Pattern table (pick ONE per strip, gag-structures §3)

| Pattern | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Classic / rule of three | normal situation | pattern set | pattern confirmed | pattern broken |
| Misdirect (hard punchline) | premise | conflict | reader thinks they know | surprise reveal |
| Soft punchline | premise | conflict | physical/pun gag | reaction shot |
| Escalation | small request | bigger ask | absurd ask | deadpan acceptance / reveal |
| Misunderstanding | two tracks start | conversation splits | visual reveal of both realities | mutual confusion beat |
| Tiny rebellion | rule stated | rule seemingly followed | loophole revealed | authority defeated, deadpan |
| Slice-of-life | ordinary moment | moment continues | wrong-but-charming conclusion | reaction |

Rule of three in 4 panels: P1–P3 carry the pattern (repeated action/phrase/attempt), P4 breaks it — the break must stay connected to the pattern (gag-structures §4).

---

## 4. Pre-flight audit (run against §6 failure modes before submitting)

- [ ] Twist exists; test: could P4 move earlier? If yes, twist is too weak.
- [ ] Twist not in P2; test: delete P3–P4 — does the strip still work? If yes, twist is misplaced.
- [ ] No explanation lines in P4.
- [ ] ≤2 bubbles, ≤15 words/panel, ≤60 total; read aloud with a pause between panels — nothing stiff.
- [ ] 1–2 characters; premise works in isolation.
- [ ] P4 composition differs from P1–P3.
- [ ] Every action line renderable (no internals, no sound-only info).
- [ ] Every gag derivable from a character's behavioral rule (bible).

---

## 5. FLUX prompt handoff note (for `coder`)

Per panel, prompt order: **identity block verbatim** (from the stream bible `streams/<slug>/characters.md`) → scene/pose/setting → panel beat. One identity block per character in-panel, two blocks max per strip. On-screen text (phones, kiosks, receipts) must be quoted exactly in the action line so the pipeline can render or overlay it.
# Reference Analysis — 4-Panel Funny Strip

Task: t_747783b7 · Status: reference image unavailable; conventions analysis substituted (per task body).

## 1. Access Blocker (the Facebook reference)

- **Target:** Facebook post by Nathan W. Pyle, fbid=1737948421033605.
- **What happened:**
  - Image is login-gated. CDN fetch returned HTTP 403; logged-out view renders blank.
  - The placeholder saved at `research/fb-reference.png` is a 22-byte file containing the text `URL signature mismatch` — a failed download, not an image. It has been kept only as a record of the failed fetch; it is **not usable** for analysis.
  - Public search for the post (site:facebook.com, "Nathan W. Pyle" + Tom Cruise height) surfaced only unrelated public posts; the specific post and its comments are not indexable without login.
- **What we know from the task brief:** post comments suggest a gag about Tom Cruise's height — i.e., a **relatable-situation premise with an observational/physical punchline**, consistent with light-humor 4-panel conventions (see §2). No panel-level claims can be made without the image.
- **Recovery path:** if David pastes the image into chat, save it at this path and replace §2's generic layout with a real beat-by-beat breakdown (panel count, layout, dialogue density, art style).

## 2. Publicly Documented 4-Panel Strip Conventions (substitute analysis)

### 2.1 Format conventions

- **Panel count & layout:** four equal panels. Western strips: horizontal row, left-to-right. Japanese *yonkoma* (4-koma): vertical column, top-to-bottom; equal frames are the norm because rhythm depends on regularity. Web/social versions often use a 2×2 grid or tall vertical stack. Sources: comicory.com yonkoma guide; aethelanimation.com "Yonkoma: a story in four panels".
- **One self-contained gag per strip.** A strip should land without prior context even when serialized (comicory). Daily newspaper strips (Peanuts, Calvin and Hobbes, Garfield) typically run 3–4 panels per strip (comicory).
- **Cast size:** one or two characters max per strip; a yonkoma can't open with three named characters and backstory (comicory "Common 4-Panel Mistakes"). Recurring characters pay off here: readers who know a character need no setup, freeing panel 1 (blankcomic.com 4-koma template).
- **Punchline in the last panel** is the dominant convention for funny strips (Adobe Firefly comic-strip guide; paneloai.com).

### 2.2 The dominant structural model: kishōtenketsu (ki-shō-ten-ketsu)

Japanese four-act structure, one beat per panel (comicory; blankcomic; aethelanimation):

| Panel | Beat | Job |
|---|---|---|
| 1 | Ki — introduction | Who is here, where, what is normal. No conflict yet. |
| 2 | Shō — development | Continue the situation; build the expectation. |
| 3 | Ten — twist | Introduce the unexpected; the reader's mental model breaks or rotates. |
| 4 | Ketsu — conclusion | Land the result/reaction/punchline. Show, don't explain. |

Key nuance: unlike Western three-act structure, kishōtenketsu **does not require conflict** — the twist can be a reframing or a quiet observation, which is why it works for relatable slice-of-life comedy (comicory; blankcomic).

### 2.3 Western alternative: compressed three-act + punchline

Setup (P1) → complication (P2) → escalation (P3) → punchline (P4). Works for joke strips but "feels mechanical" for character/slice-of-life beats (comicory). Battle Badgers' craft guide describes the same shape: panel 1 normal, panel 2 disruption, panel 3 escalation, panel 4 payoff "fresh but inevitable in hindsight" (battlebadgers.co.uk).

### 2.4 The two classic formulas (Christopher Hart)

From comic artist Stan Yan's account of Christopher Hart's *Drawing on the Funny Side of the Brain* (kidscomicsunite.com interview):

- **Hard punchline:** P1 premise → P2 setup/conflict → P3 second setup (misdirect: make the reader think they know what happens) → P4 unexpected surprise.
- **Soft punchline:** P1–P2 same → P3 punchline (best for physical gag or pun) → P4 **reaction shot** that gives the reader permission to laugh. Bill Watterson (Calvin and Hobbes) is cited as a master of the soft punchline.

### 2.5 Documented worked examples

- **Peanuts football strip** (comicory breakdown): P1 Charlie Brown holds ball → P2 Lucy waits → P3 he runs → P4 Lucy pulls the ball away, he flies. Compressed three-act; lands instantly because readers learned the structure over decades — an argument for recurring characters and repeated formats.
- **Yotsubato!** (comicory): P1 sees something new → P2 inspects it → P3 wrong-but-charming conclusion → P4 reaction. Pure kishōtenketsu, no conflict.

### 2.6 Dialogue density (measured conventions)

- ~8–15 words of dialogue per panel, 40–60 words total for the strip (comicory beat sheet).
- 1–2 small bubbles per panel; balloons over 20 words read as too long for the format (blankcomic; comicory).
- Cut every word the picture already shows (panelwright.studio 4-koma guide).
- A silent panel (no text) before/at the punchline is a documented timing device (blankcomic; aethelanimation; paneloai).

### 2.7 Layout craft for generation

- Keep panels 1–3 compositionally similar (same character position, same background) so panel 4's change reads as emphasis (battlebadgers).
- Flip composition/character side or switch to close-up only in panel 4 for the punch (battlebadgers; paneloai "make the punchline panel the clearest: fewer details, bigger expression").
- Equal panel sizes; the rhythm depends on it (blankcomic).

## 3. Implications for Comic Forge

1. Target script shape: 4 beats, one per panel, punchline/twist in P3 or P4 depending on hard vs soft punchline; reaction shot acceptable in P4 for soft punchline.
2. Budget: ≤2 lines per panel, ≤15 words per panel, ≤60 words per strip; prefer showing over telling.
3. Cast: 1–2 characters per strip from a small recurring bible (ticket C) — recurring casts reduce setup burden.
4. Premise filter: every premise must work in isolation, need no pop-culture knowledge, and contain a breakable everyday expectation.
5. Re-analyze if the reference image ever becomes available (see §1).
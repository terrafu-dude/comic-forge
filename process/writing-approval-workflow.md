# Writing → Approval → Selection workflow

Ticket: t_71ddb048 · Inputs: `process/agent-roster.md`, `scripts/template.md`,
`streams/<slug>/characters.md` (per-stream cast bible; see `process/stream-architecture.md`), `research/gag-structures.md`.
Scope: stages 1–4 of the pipeline map in `agent-roster.md` (idea batch → script draft →
David approval → selection). Render and QA stages are covered by
`process/image-pipeline.md`.

Roles are exactly the roster's five profiles + David. No phantom roles:

| Role | Profile |
|---|---|
| Coordinator | `default` |
| Idea & research | `researcher` |
| Script writer | `writer` |
| Image-gen operator | `coder` |
| QA | `sysop` |
| Approval gate (human, never a card assignee) | David |

---

## Stage 1 — Idea batch

**Owner:** `researcher`
**Artifact:** `streams/<slug>/ideas/idea-batch-NNN.md` (NNN = zero-padded per-stream sequence, 001, 002, …)
**Reject path:** David rejects the whole batch → `researcher` is handed the rejection
notes and produces `idea-batch-NNN-b2.md`. A second failed batch on the same theme stops
and escalates to David; `researcher` never spawns a third attempt unilaterally.

### Batch rules
- **5–8 premises per batch** (roster §researcher). Fewer than 5 = not a batch.
- Premises come from David's theme requests or from gap analysis of already-approved
  scripts (don't repeat a gag pattern twice in a row).
- Every idea batch belongs to exactly ONE stream; batches never mix streams; the batch header carries the stream slug.

### Idea entry format (every premise)
```markdown
### Idea <N> — <one-line setup>
- **Setup (one line):** <the situation, plain language>
- **Characters:** <1–2 names from the stream's characters.md; trio only for group scenes>
- **Category:** <from the stream's category set in streams/<slug>/characters.md §Categories>
- **Punchline sketch:** <the final beat, stated plainly — written first>
- **Why it lands:** <one line: which gag-structures pattern it rides>
```
The punchline sketch is mandatory: a premise without a known ending is not ready to
script (template.md §0 rule 7 — punchline first, work backwards).

---

## Stage 2 — Script draft

**Owner:** `writer`
**Input docs:** exactly three sources —
1. `streams/<slug>/ideas/idea-batch-NNN.md` (the approved premise set),
2. `streams/<slug>/characters.md` (identity blocks + behavioral rules; gag must derive from
   a character quirk, per template.md §4 audit),
3. `scripts/template.md` (format and hard rules §0).

**Artifact:** `streams/<slug>/scripts/<prefix>-NNN.md` per strip, built on template.md §1–§3, passing the
§4 pre-flight audit before submission. IDs are stream-scoped — each stream numbers from 001
with its registry prefix (`tech-001`, `spooky-001`, `axo-001`); `draft-NNN` elsewhere in
this doc means `<prefix>-NNN` within the stream. Header carries a status line:
`STATUS: DRAFT` — later flipped by the coordinator only (see Stage 3).

**Draft numbering:** `draft-NNN` matches the strip/idea number, never reused. Rejected
drafts stay on disk with `STATUS: REJECTED` (roster gate rule: nothing is deleted); a
revision of draft-007 round 1 is still draft-007, round 2 is draft-007-r2, etc.

**Reject path (writer-internal):** if `writer` discovers mid-draft that the premise
cannot work (no punchline after 2 honest attempts), do not ship a weak draft. Comment on
the draft ticket: `PREMISE UNUSABLE: <reason>` and return the idea to `researcher` with a
note. This does not consume a revision round.

---

## Stage 3 — Approval gate (David)

**Owner:** David decides · `default` routes and records · **no worker may proceed without this gate.**

### What David receives
`default` sends David, per draft:
1. The **full script text** (metadata header + all 4 panel blocks) in the chat or as a
   kanban comment on the draft's ticket — paste the text, don't just link it.
2. The **pre-flight audit checklist result** (template.md §4) so he knows it was checked.
3. A one-line ask: *"approve / revise / reject draft-NNN — <title>?"*

### Verdict vocabulary (exactly three)
| Verdict | Meaning | Required extra |
|---|---|---|
| `APPROVE` | Script is final as written, eligible for Stage 4 selection | — |
| `REVISE` | Keep the script, change specific things | David's notes, itemized |
| `REJECT` | Drop this script | reason, one line |

No other verdicts. "Maybe" is not a verdict; if David is unsure, `default` asks one
clarifying question and re-presents.

### Where the verdict is recorded (two places, both durable)
1. **Kanban comment on the script ticket**, verbatim:
   `GATE-1 VERDICT: <APPROVE|REVISE|REJECT> — <notes>` (David's words for notes, no
   paraphrasing). `default` then updates `scripts/draft-NNN.md` header:
   `STATUS: APPROVED` / `STATUS: REVISING` / `STATUS: REJECTED`.
2. **`process/approval-log.md`**, one appended line per decision:
   `| <date> | <slug> | <prefix>-NNN | <verdict> | <notes verbatim> | <kanban ticket id> |`

### The no-unapproved-render rule (checkable)
> **NO script renders without a recorded `APPROVE`.**

Checkable form — `coder` must, before any render:
1. `grep '^STATUS:' streams/<slug>/scripts/<prefix>-NNN.md` shows `APPROVED`.
2. A matching `APPROVE` line exists in `process/approval-log.md` for that draft.
3. The kanban ticket carries a `GATE-1 VERDICT: APPROVE` comment.

All three, or stop and ask `default`. There is no verbal-only approval: David may say
"looks good" in chat, but `default` must record it as a ticket comment before render is
authorized. If a render was ever run without these three marks, `coder` halts the strip
and flags it in the ticket; `default` investigates before any further work.

---

## Stage 4 — Selection (which approved scripts render first)

**Owner:** David chooses · `default` records the choice · **Artifact:** selected strip ids
appended to `process/approval-log.md` (`SELECT <draft-id>` lines), and the render ticket
for `coder` references only selected ids.

`APPROVED` ≠ rendered. David picks the render order from the approved pool using these
criteria, in order:

1. **Gag strength** — would the punchline land with zero context? Rank by the
   template.md §4 twist tests (P4 can't move earlier; deleting P3–P4 breaks the strip).
2. **Render feasibility — panel complexity** — fewer characters on-panel, simpler
   scenes, less on-screen text render first. Two-character, single-location strips rank
   above multi-location or text-heavy ones.
3. **Render feasibility — character count** — strips using characters with existing hero
   refs (`streams/<slug>/renders/hero/*.png`) rank above strips needing new hero refs.

`default` keeps the approved pool visible (open approved drafts) so David can re-rank at
any time; selection is reversible until the render ticket is claimed.

---

## Stage 5 — Revision loop

**Owner:** `writer` revises · `default` counts rounds · limit enforced by `default`.

- **Max 2 revision rounds per script** (project standing constraint, roster).
- A round = one `REVISE` verdict → one revised draft → re-presentation to David.
- Round accounting lives in the approval log; `default` is the counter.
- **After round 2 without `APPROVE`: shelve.** The draft's status becomes
  `STATUS: SHELVED`, it leaves the approved pool, and it never re-enters the gate
  without David explicitly reviving it ("revive draft-NNN").
- Shelving prevents infinite tweak loops: the cost of a third round is always higher
  than writing a new script from a fresh idea batch.
- REJECT verdicts skip the loop entirely (no rounds; the idea is dead, though a new
  script may reuse the category with a different punchline).

---

## Gate summary (owner / artifact / reject path)

| Gate | Owner | Artifact | Reject path |
|---|---|---|---|
| 1. Idea batch | `researcher` | `streams/<slug>/ideas/idea-batch-NNN.md` | David rejects batch → one re-batch, then escalate |
| 2. Script draft | `writer` | `streams/<slug>/scripts/<prefix>-NNN.md` | `PREMISE UNUSABLE` comment → back to researcher, no round cost |
| 3. Approval | David (recorded by `default`) | ticket comment + `approval-log.md` + draft STATUS line | REJECT → draft shelved on disk, nothing deleted |
| 4. Selection | David (recorded by `default`) | `SELECT` lines in `approval-log.md` | Un-select until render ticket claimed; after claim → Gate 2 rules |
| 5. Revision cap | `default` counts, `writer` acts | approval-log round count | Round 2 exhausted → SHELVED, revival only by David |

## Cross-reference notes
- The original single-cast bible `characters/characters.md` (t_a1ebd7ba) is SHELVED
  reference; per-stream bibles `streams/<slug>/characters.md` are authoritative
  (`process/stream-architecture.md`). The roster's stale `characters/bible.md` reference
  has been corrected.
- Drafts must obey template.md §0 hard rules; the §4 pre-flight audit is part of the
  approval packet David receives, so a weak draft never reaches the gate.
- All durable artifacts live under `/opt/data/projects/comic-forge/`; scratch workspaces
  are GC'd, so every producer copies finals into the project tree before completing.
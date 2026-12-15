# The dream note

`kb.paths.dreams/YYYY-MM-DD-dream.md` (`-2` suffix if one exists for that date). If the
folder doesn't exist: create it and its `index.md` (no frontmatter), register the note's
own `type` in the live `kb.types_registry` file with a one-line justification, and add the
folder to the knowledge base's own folder tables per its conventions file.

```yaml
---
type: Dream Log
title: Dream - <one clause of what happened> (<readable date>)
description: One sentence, lifted into the dreams folder's index.md.
tags: [meta, process, dream]      # existing vocabulary; at most one new topical tag
status: stable
generated: { by: kb-dream, at: <ISO 8601> }
---
# Dream - <title without date>

**When:** <date>, scheduled run · **Mode:** incremental | full · **Read:** log.md + N
session notes + inbox + <scope> · **Access:** <how this run reached the knowledge base>

## What I curated
| Change | File | Action | Why |
|---|---|---|---|

## Learned (signal extraction)
- **<fact>.** Recorded to [<memory entry>](../<path>.md). <source note, one clause>.

## Surfaced for you
- **<Judgement call, fold proposal, or insight>.** Why it needs you, concrete options. (`dream:<yymmdd>-N`)

## Flags
- **Stale:** ... · **Open follow-ups:** ... · **Name/fact watch:** clean | ... ·
  **Provenance timestamps:** clean | ... · **Failed writes:** ... (single occurrences;
  escalate on repeat, see `repetition-bar.md`) · **Machine-voice:** clean | N sentences
  rewritten · **Drafts reaped:** N · **Registry review:** (monthly only) · **Voice:**
  ledger N promoted, N proposed | nothing new · re-sample done | due since <date> ·
  **Health:** <tag>: <why> | not measured (no local access), per `kb-health.md` ·
  **Customers:** N refreshed, N created, N deferred (<slugs>), N append-only, N
  questions raised, per `customer-notes.md` | step skipped
```

"What I curated" is a table because it is a ledger, not a narrative: one row per change,
four short cells, no cell running to a paragraph. Only "Surfaced" earns prose, and only
the sentence that makes the ask legible.

**Surfaced items are plain bullets, never checkboxes.** The board line is the only place a
tick acts; an unticked box in the note reads as an open to-do long after its line closed
(153 such boxes had piled up across the dreams by 15 Dec 2026, 142 of them already settled).
Each bullet ends with its board tag in brackets, so the note and the board line can always
be matched, and keeps the whole ask: what, why it needs the user, the options, the source
link. The note is the lasting record once the board line is closed or pruned, so never
shorten a bullet to the board line's wording.

**Bad** (one row, one paragraph, mostly re-explaining a note that already exists):

> | Update | `log.md` - Backfilled three deferred entries for notes written by idea-spar
> and session-log. Each entry records what the note argues about the opportunity, the
> reasoning behind that position, which existing notes it links to, whether it has been
> added to the folder index, and the outcome of the attempted tracker label write, which
> was rejected by the screen scheme. |

**Good:**

> | Change | File | Action | Why |
> |---|---|---|---|
> | Update | `log.md` | +3 deferred entries backfilled | scout/wireframe runs exceeded connector rewrite threshold |
> | Index | `Dreams/index.md` | +1 row, newest first | today's dream note |

No `verified`. Drop empty sections. A near-empty dream is fine - "quiet dream, nothing to
curate; N follow-ups still open". A completely clean, insight-free pass with no open
follow-ups is a single `log.md` line and no note at all - see `SKILL.md`'s rules.

## Maintenance contract for this run's own writes

Every note or move this run makes owes, per `kb-conventions.md`'s index/log maintenance
contract: the affected folder's `index.md` line, the dreams folder's own `index.md` line,
and a root `log.md` line under today's heading with a bold verb. `log.md` is append-only:
a change that makes an earlier line stale gets a `**Correction**` entry, never a rewrite
in place - this applies to lines this same run wrote earlier today too.

**The attended backlog.** Retyping a file is this run's job while it is under
`kb.log_size_cap_kb.writers`: an index of 10 to 20 KB is written and read back, not
deferred. Over that cap, on a connector that only replaces whole files, an unattended run
does not retype it (in practice `Memory/index.md`, `Dreams/index.md` and
`Voice/edits-ledger.md`; `log.md` is kept under the cap by rotation, `log-rotation.md`).
It adds one `Deferred` row per file to "What I curated" with the count owed, and the work
goes on the one attended-backlog line (`notification-shape.md`). Nothing about it is kept in
state, because all of it can be found again: an owed index row is a note missing from its
folder's `index.md` (pass 2), an owed ledger entry is a session note's `## Voice and tone
feedback` dated after the ledger's newest entry, an unmarked ledger item has no
`Promoted:`/`Proposed:` marker. An attended run with `kb.local_root` clears the backlog in
this step by inserting the rows and markers in place with a local edit, never a retype, then
reads each file back. A `settle` dispatch on the backlog line first re-counts what is
owed from the vault through the connector listing (the same sizes and marker counts); if
nothing is owed it returns `done` (report_line: the backlog is already clear), else, with
no `kb.local_root`, `partial` with the counts ("needs an attended dream"), never a retype.

**`log.md` line shape:** one line, not a paragraph - bold verb, path or link, what
changed, a very concise why. Keep every fact an audit would need (path, direction of a
move, old value of a corrected fact, the recycle path, whether a downstream write
succeeded or was rejected); cut everything that restates the note's own argument.

**Before finishing, resolve every link this run wrote** (dream note, index entries,
`log.md` lines) - a dead link written by this skill's own output surviving to the next
dream is the exact defect the link pass exists to catch, and it should never find one of
its own making.

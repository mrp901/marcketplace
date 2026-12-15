# Fold proposals

This is the safety split that matters most in this skill. Signal extraction writes freely
into `kb.paths.memory` - that is the auto-apply zone, and nothing there steers behaviour.
The moment a settled correction would change what another skill *does*, this skill stops
writing and starts proposing.

## When a correction is "settled"

A memory entry is a fold candidate once it is a **correction** (not a preference or a
decision - those may also be worth folding, but the correction shape is the strongest
signal something a skill got wrong needs fixing) and it has stood for at least one prior
dream cycle without being itself contradicted. A correction seen for the first time this
run is written to memory and left `fold_status: none`; it becomes a candidate on the
*next* dream that finds it still standing. This one-cycle wait is deliberate: a correction
that gets re-corrected within a day should never turn into a skill-file edit proposal for
the wrong version of the fact.

An incremental run reads only the session notes since the last dream, so nothing brings an
older entry back for that next look. Each non-quiet run (not a health-only run) therefore
lists `kb.paths.memory` (one listing read) and reads up to five entries still at
`fold_status: none` that predate this run's `last_dream_at`, oldest first, within the read budget. A correction whose
governing skill can be named goes on to the steps below. Anything else - a fact, a
decision, a preference no skill's output turns on - is set to `not_needed` in place, with
`generated` moved per the provenance rule, and one Curated row in the dream note per entry
changed (the memory entry's name and the one-line reason), so a wrong call can be found
and reversed. An entry whose own body says it waits on the
user (an open question, an unanswered ask) stays `none` and is named in Flags as waiting.

## Identifying the governing skill

For each candidate, name the skill whose output that correction constrains - the skill
whose `SKILL.md`, `references/`, or profile-driven rule produced the wrong behaviour in
the first place. Evidence for this comes from the memory entry's own `source` (which
session, doing what) and, where the correction concerns a category this plugin already
taxonomises, `handler-contract.md`'s category table. Never guess past what the source
supports - if the governing skill genuinely isn't identifiable from the evidence in hand,
leave `fold_status: none` and surface the correction itself as a cross-session insight
(pass 7) instead of forcing a fold proposal onto the wrong target.

## Drafting the proposal

The proposal is the exact edit, not a description of one: a diff-shaped block naming the
target file, the line or section it touches, and the replacement text - written so a human
(or a later `skill-eval` pass) could apply it verbatim. It goes in the dream note's
Surfaced section and, if it is actionable in one tick, a matching `dream:` line in For
you. Every drafted fold also gets a `state.proposals` record (`kind: skill_fold`, the
target skill as `candidate`), written in the same run, so a `settle` tick on its line
finds it by `id`.

```markdown
- **Fold: `<skill>/SKILL.md` <section>.** <one clause of what's wrong now>. (`dream:<yymmdd>-N`, `fold-<yymmdd>-N`)
  Proposed edit:
  > <the exact replacement line or block>
  Source: [<memory entry>](../<path>.md), settled since <date>.
```

## Never applied, only proposed

This skill never edits another skill's `SKILL.md`, `references/`, or any profile/state key
that changes behaviour, under any circumstance, including an unattended run and including
a ticked board line - the `settle` handler mode (see `SKILL.md`'s `## Handler mode`)
checks whether the edit has already landed by other means and updates the memory entry's
`fold_status` to `applied` if so, but it does not perform the edit itself. Tick the fold
proposal only tells `kb-dream` to check again next pass, never to write the change.

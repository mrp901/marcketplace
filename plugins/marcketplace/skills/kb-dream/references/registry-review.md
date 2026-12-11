# The monthly registry review

Runs whenever `state.cursors.kb-dream.last_registry_review_at` is 30 or more days old, on
any non-quiet run, incremental or full, attended or not (not on a health-only run), and
on request. It reads and
writes state only, never a knowledge-base file, so nothing about a run's access is a reason
to skip it, and a run that misses it is picked up by the next one, not next month's full
dream. Reads `state.tally`, `state.outcomes`, `state.suppressions`,
`state.patterns_blocked` (all four in `proactive-router`'s shard, read by id) and
`state.proposals` - all written by `proactive-router`, none of them by this skill - and
produces a compact summary plus at most three proposals.

## Reading the tally

For each `category` in `state.tally`: `proposed`, `ticked`, `deleted`, `edited`,
`unmapped_ticks`. Mapping proposals are `proactive-router`'s alone: it opens one on the
first unmapped tick, so this review never raises one. It may name an open mapping
proposal in the summary when the tally shows the user still ticking that category.

## At most three proposals

Raise only lifts, most evidence-backed first, and stop at three even where more evidence
exists - a longer list stops being worth reading:

- **A lift** for a suppression pattern (`state.suppressions`) that now looks wrong - the
   same `channel:category` pattern the user is starting to tick again despite the
   suppression, or a pattern whose deletions were long enough ago that it may no longer
   apply.

A handler whose output the user keeps editing is no longer this review's to raise:
`skill-health-check` reads the same tally and voice ledger, scores the handler amber or
red, and a red puts the "run skill-eval on it?" question on the board. One path to
`skill-eval`, not two.

Each proposal is one line in the dream note's Surfaced section and, if it's actionable in
one tick, one `dream:` line in For you.

**A proposal is also written into `state.proposals`,** with `kind` set to the matching
value: `suppression_lift` for a block that now looks wrong. (`skill_fold` records are
written when the fold is drafted, per `fold-proposals.md`; `mapping` is
`proactive-router`'s.)

Writing the record is what makes the board line mean anything: a tick on it dispatches
`settle`, which finds the proposal by its `id` and marks it accepted (a lift is then applied
by `proactive-router`, which owns `state.suppressions`, on its next run; a fold is never
applied, only marked accepted for a human to make). A proposal that exists only as prose
in the dream note can be read but never acted on.

Writing the record is not applying the proposal. The propose-only rule is unchanged: this
skill writes a record that a change has been proposed, never the change itself.

## Sixty-day dismissal

The one write this skill does make to `state.proposals`: any entry whose `opened_at` is 60
or more days in the past and whose `status` is still open gets `status: dismissed`. This
is `handler-contract.md`'s own explicit assignment ("dismissed by kb-dream's monthly
pass, not by the router itself") - purely a status flip on an existing record, never a new
proposal and never a deletion.

## Write-back

`state.cursors.kb-dream.last_registry_review_at` = now, whether or not any proposal was
raised.

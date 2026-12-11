# Board lines and the run record

## Settle carried-forward lines first

`chat: read canvas`, For you. Every line this skill has ever written carries a
`dream:<yymmdd>-N` tag (`../../../shared/surface-protocol.md`), category `kb-maintenance`.
Settle per "Settle before you append":

- A **ticked** line is the hub's. It dispatches this skill's `settle` mode, which does
  the work and returns; briefing closes the line once the hub's `done` sub-line is there.
  This run leaves it alone and never re-posts what it describes.
- An **edited** line's wording stands. A **deleted** line is never re-added. An
  **untouched** line rolls forward.

**Once, on the first run under 1.12.0 that reads the board:** append the tick effect below
to each of this skill's own `dream:` lines that is untouched, unticked, lacks one and has no
sub-line, and set its `items.<tag>.text` to the new text in the same write; then record
`cursors.kb-dream.tick_effects_backfilled`. Never touch a line another skill or the user
wrote (`../../../shared/surface-protocol.md`, "Old lines get their effect once").

Never tick, close or delete a line yourself. The old step where this skill settled its
own ticked items on the next pass is gone: one flow, the Router acts on every tick.

## Then post this run's lines

One `chat: update canvas` batch, one line per Surfaced bullet, every Surfaced bullet, no
exception for one that looks small, in the protocol grammar, reading as the action a
tick causes and ending with what the tick does:

```
- [ ] (dream:260922-1) 🧹 merge the two onboarding retro notes into one, keeping the August one as current · Inbox/2026-08-24-onboarding-retro.md · tick → kb-dream applies the fix
- [ ] (dream:260922-2) 🧹 lift the suppression on #eng-bugs:ticket-minor, you have ticked three since it was blocked · state · tick → marks the lift accepted (the router lifts it next run)
- [ ] (dream:260922-3) 🧹 fold: add the "never assume a type is unregistered" rule to session-log/SKILL.md, per the memory entry · Memory/2026-09-12-type-registry.md · tick → marks the fold accepted (nothing is edited)
```

The effect is the one `../../../shared/surface-protocol.md`'s table gives for `kb-maintenance`,
by what `settle` will do: **`tick → kb-dream applies the fix`** for curation, a merge, a
voice proposal or a new register (the tick is the user's evidence, so `settle` applies it);
**`tick → marks the lift accepted (the router lifts it next run)`** for a suppression lift;
**`tick → marks the fold accepted (nothing is edited)`** for a skill-fold proposal, which this
skill never applies. Never promise more than the tick does: a fold's line must not say
"applies".

If a bullet doesn't deserve a board line, it wasn't a Surfaced item and belongs in Flags
instead. Nothing actionable means nothing appended and no canvas call.

**One attended-backlog line, never one per deferral.** Everything an unattended run cannot
do (the deferred index rows and ledger work in `dream-note-format.md`, "The attended
backlog", and the voice re-sample once due 7 days) shares one line, posted when the first
of them appears and never again while it is open; the run note and dream note carry the
current counts. It reads as the ask, not the backlog:

```
- [ ] (dream:261211-1) 🧹 attended dream owed: 24 Memory and 9 Dreams index rows, 10 ledger items, voice re-sample due since 25 Nov · say "dream" in a local session · tick → kb-dream clears it at the next attended dream
```

The tick effect is this line's own: a cloud `settle` cannot do the work, so the line must
not promise `applies the fix`.

## Then record the run

No post, no webhook. Write `state.runs.kb-dream`:

```yaml
kb-dream:
  last_run_at: 2026-09-22T02:05:00+10:00
  status: ok            # quiet on a genuinely quiet run
                        # partial only when an owed dream note, memory entry or log line
                        # did not land (a deferred index row does not count)
  note: "curated 4, surfaced 3 · flags: 1 stale name pair · closed since last dream: 2 done by you, 1 by me"
  ref: Dreams/2026-09-22-dream.md
  health: {tag: amber, why: "unmarked voice-ledger items 5, run the voice review", at: 2026-09-22T02:05:00+10:00}
```

`health` is the knowledge-base verdict (`kb-health.md`), written only by a run that could
measure it, and never a board line; the briefing repeats it while it is amber or red.

`note` is at most two lines: the Curated count and Surfaced count, then the condensed
Flags and what closed since the last dream. Depth lives in the dream note. The briefing's
Runs block carries this to the user; `profile.briefing.expected_runs` calls this skill
overdue if it stops running, which replaces the old proof-of-life post. A run that did the
registry review or the re-sample adds its summary to the note's second line.

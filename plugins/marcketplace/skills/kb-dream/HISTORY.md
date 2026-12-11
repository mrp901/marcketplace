# kb-dream - design rationale (for editors; not loaded at runtime)

## 2026-12-11 skill-eval (red health): unattended runs that write, and a learning half that runs (proposed)

Two red checks (6 and 11 Dec): three read-only cloud runs in three weeks (21 Nov, 10 Dec,
11 Dec), three settles partial on the same index backfill, registry review 70 days overdue,
20 memory entries at `fold_status: none`, voice asks landing as one board line per session.
What worked is untouched: settles that could act came back `done` with report lines, and
Surfaced items keep their own tags.

- **Folder ids came from a name search.** `sharepoint_folder_search "Dreams"` also matches
  `.utility/dreams` and this skill's own `.utility/dream-recycle/<date>/.../Dreams`; on 10 Dec
  the cloud run saw only those. A by-path listing of `kb.remote.path_prefix`
  (`file:///<driveId>/<path>`) returns every top-level folder with its id in one read
  (checked 11 Dec: it returned the real `Dreams` id). Rejected: pinning ids in the profile
  (a new key, and stale the day a folder is recreated).
- **Full mode and the registry review never ran unattended.** Nothing said full needs an
  attended run, yet the 2 to 9 Dec runs all chose incremental and wrote "needs an attended
  run". The registry review reads and writes state only, so it now has its own 30-day clock,
  as the voice re-sample got in 1.4.0; the mode rule says an unattended fire counts.
- **Large files.** The 20 KB writers' cap now also bounds what an unattended run retypes, and
  everything over it shares one attended-backlog line, derived from the vault each time, no
  state key. Below the cap retyping is expected (runs had deferred 10 to 20 KB files too).
- **Status.** A run whose dream note, memory entry or log line did not land is `partial`; the
  "nothing to curate" pass records `ok`, not the off-schema `done` the 25 Oct check caught.
- **Folds.** Incremental runs never re-read an older memory entry, so `none` had no way out.
  Each run now sweeps up to five.

## 2026-11-10 neutral channel field (1.14.0)

`customer.reseller` became `customer.via` (the partner or channel a customer buys through) so the
contract carries no sector-specific word. The old key stays readable as an alias, `via` wins when
both are present, and this skill rewrites a legacy key to `via` on the next refresh of a note it
owns (a human-owned note is left as written). The "never auto-create a reseller" rule is now
"never auto-create a channel partner". No state change.

## 2026-11-09 refresh customer notes; carry unmeasured health values (1.13.0)

Customer context sat scattered across meeting notes, memory entries, drafts and session logs, and
every drafting task re-assembled it. One hub note per customer (`shared/customer-notes.md`) is now
refreshed here, in one new step (5a), and read first by the skills that are handed a customer's name.
`kb-dream` is the only writer, so there is one place to get it wrong and one place to fix it.
Decisions: ownership is by section, not by detecting edits (a first design hashed the file and
kept per-note state in Confluence; a review found it fragile across runtimes and a lost entry
could overwrite the user). Each machine section says so in a comment, the user's section is read
first and wins, and a source that conflicts with it is raised once as a question and changes
neither side. A note whose `generated.by` is a human is append-only. Each note keeps its own
refresh clock (`customer.evidence_through`), so there is no per-note state and the 1.12.0 shard
rewrite is harmless; stalest first, capped per pass. The step runs after draft reaping and uses
the reads left over; a monthly full pass has the room to catch up. Channel partners are never
created automatically. Readers resolve a named customer through `Customers/index.md` aliases (+2 reads).
Never on a health-only run.
`SKILL.md` was at the 150-line cap, so the step is one line and the detail is
`references/customer-notes.md`.
Bug fixed alongside: a health-only run dropped `learning.confirmed_repeats` from
`last_health_values` (seen once), because that run adjudicates no repeats and the scorer
only kept what it measured. `kb_health_score.py` now carries any unmeasured prior value forward
(`carried`, not graded, at most 30 days, dated in `last_health_values_at`); `scripts/test_kb_health_score.py` covers it.
## 2026-11-04 tick effects on `dream:` lines (1.12.0)

Every `dream:` line now ends with what its tick does. The default is `tick → kb-dream applies
the fix`; a fold proposal says `tick → marks the fold accepted (nothing is edited)` and a
suppression lift says `tick → marks the lift accepted (the router lifts it next run)`, because
`settle` never applies a fold and the router applies a lift. A line must not promise more than
the tick does. The category stays on the board: a tick dispatches `settle`, which acts. On its
first run under 1.12.0 it backfills the effect on its own old untouched `dream:` lines, once
(`cursors.kb-dream.tick_effects_backfilled`).
`SKILL.md` was already at the 150-line cap, so the effect table lives in
`references/notification-shape.md` and the Surface paragraph was reflowed, not extended.

## 2026-11-03 fold vault-pulse in, cut follow-up escalation, state the purpose (1.11.0)

Usage evidence: the user works in attended sessions, not by ticking the board,
`vault-pulse` scored red five runs on one number with no action, and the "settle the follow-up
open N dreams" escalation was the main source of board bloat. The user's stated goal for this
skill: "I just want to keep a second brain as a first port of call for the AI harness I use."

- **Purpose first.** The opening paragraph and the description now say each pass is judged by
  whether the vault is easier for an agent to find and trust. The passes themselves are
  unchanged.
- **Follow-up escalation cut.** `references/followup-escalation.md` and the
  `cursors.kb-dream.open_followups` ledger are gone. Pass 5 still lists the open follow-ups it
  sees in the session notes it reads, once, in Flags; nothing carries them across dreams and
  nothing becomes a `dream:` line. Lines the old rule already wrote still settle (`## Handler
  mode`) and expire (1.10.4). The earlier rationale below (chronic follow-ups never reached the
  user) is superseded: a follow-up that matters lives in its session note and the user's own
  list, not on a board line this skill re-raises.
- **`vault-pulse` folded in as flow step 10**, `references/kb-health.md`, two ported scripts
  (`scripts/kb_health_metrics.py`, `scripts/kb_health_score.py`). Kept: freshness, capture,
  reuse, consultation, the three learning signals and the Inbox-age backlog signal. Dropped:
  the open-follow-ups count (with the escalation), the heartbeats (`briefing.expected_runs`
  and `skill-health-check` already watch whether this skill runs), the separate log file, the
  headless runner (`run_pulse.py`) and the SessionStart reminder (`pulse_reminder.py`). The
  verdict is `runs.kb-dream.health`; it never writes a board line.
- **Where it runs.** The measure reads local files and Claude transcripts, so a run with no
  shell or `kb.local_root`, or a failing script, skips it and leaves the last verdict standing,
  instead of overwriting a real reading with "unmeasured". The scheduled dream is a cloud
  routine, so on its own it never measures: the `health` argument (`/marcketplace:kb-dream
  health ...`) runs only the verdict, for the local scheduler `vault-pulse` used to have. A quiet run still measures: stalled capture is what a quiet
  dream sees, and the scripts cost no connector reads.
- **Carried from the retired `vault-pulse` HISTORY:** every earlier silent failure was found by
  an audit, not an alert (a SessionEnd hook broken for days with sessions never captured, ledger
  pairs left unpromoted, a monthly review failing unattended); behaviour beats hygiene as a
  signal (links in, lookups, repeat corrections); numbers come from scripts, never a model
  impression; a signal that cannot be measured is never green; "substantive" is defined once,
  in `pending_sessions.py`; `capture.pending` counts sessions, not files. Rejected
  then and now: a model judging "usefulness" of notes, and a dashboard note in the bundle.
  The first reading on a real knowledge base was amber on a few unarchived sessions, open
  follow-ups and an old Inbox item, and green on reuse and consultation.

## 2026-11-03 name the shard seed in the state write (1.10.3)

Same cause as proactive-router: shard created at 1.3.0, before seeding existed, so its own
`dream:` items, `tally`, `suppressions`, `outcomes` and `voice_verdicts` were never copied
across and briefing's 1.6.0 migration deferred every run. Step 11 now says the write seeds
first, per `state-schema.md` "Shards".

- 1.10.2: pass 1 also fills missing frontmatter on inbox notes it leaves in place (`fold-261002-1`).
  The user's standing instruction was to always fill YAML into inbox files
  that lack it, but pass 1 only filled it when filing, so ambiguous inbox notes stayed bare. The
  edit is the one a dream pass drafted; it stays inside pass 1's act rule (mechanical, reversible,
  never a `verified` note) and leaves filename, body and location alone.

Carried from `source/vault-dream/HISTORY.md`, generalised past the one knowledge base it names:

- Modelled on the idea of a periodic "dream" over a knowledge base - read the recent past
  and the accumulated whole, hand back a merged, de-contradicted, correctly filed version.
- An earlier run cost a `log.md` correction by trusting a stale snapshot of the type
  registry rather than the live file - hence "read the live file every run" in
  `kb-conventions.md`'s type-registry rule, and step 1 of this skill's own flow.
- Two broken links written by this skill once survived a later dream because nothing
  resolved links - hence the mandatory link pass and "resolve every link this run wrote"
  in `references/dream-note-format.md`.
- Several early passes re-surfaced the same items with no acknowledgement the user had
  cleared them - origin of the "Closed since last dream" section in
  `references/notification-shape.md`.
- "The human's file is the current one, always" - rule 4 of the five-rule contract.
- The Slack-DM-plus-reaction mechanism this skill's predecessor once used was retired in
  favour of the shared canvas and webhook pattern every sibling skill already used -
  fully generalised here into `surface-protocol.md` and `notify.md`, so this port carries
  no notification mechanics of its own beyond what those two files already define.

## 2026-09-22 port to marcketplace

Renamed from `vault-dream`. This is a three-way merge plus four absorbed obligations, per
the task brief - the widest-scoped port in the project. Built against
`source/vault-dream/SKILL.md` (base curation skill and its five-rule contract),
`source/_workspace-dream.SKILL.md` (memory consolidation: signal extraction and fold
proposals), `source/_workspace-wikilink-finder.SKILL.md` (the link pass), and read-only
cross-reference against `source/session-log/SKILL.md` (a sibling subagent is porting that
skill in this same wave; its dated `Sessions/` notes are this skill's own signal-extraction
source).

**Behaviours carried over, unchanged in substance:**
- The eight-pass curation table, the five-rule contract, the supersession mechanic (banner
  plus move to a recycle location, never a hard delete).
- The "who reads what" register split - the notification is the only reliably-read output,
  `log.md` and the dream note are write-once/read-rarely and optimise for completeness over
  prose.
- The repetition bar for failed writes (kept in this skill's own `references/`, per the
  task brief, rather than folded into a shared contract - it is specific to this skill's
  own write attempts during curation/extraction/link/registry/voice passes).
- Incremental-by-default, full-on-request-or-first-of-month mode split.
- Settle-carried-forward-canvas-items-before-appending, and the tick/edit/delete semantics
  now generalised into `surface-protocol.md` rather than restated here.

**Behaviours added, the four absorbed obligations plus the new handler mode:**
1. **Signal extraction** (`references/signal-extraction.md`) - generalises
   `_workspace-dream`'s Phase 2/3 from a transcript grep to a read over `session-log`'s own
   dated notes, since this plugin's session record already exists as distilled markdown,
   not raw transcripts. Auto-apply zone: `kb.paths.memory`, dated single-fact entries, the
   contradiction rule, source attribution.
2. **Fold proposals** (`references/fold-proposals.md`) - generalises `_workspace-dream`'s
   Phase 4 fold. Never applied, only proposed; the exact edit is drafted as a diff-shaped
   block in the dream note's Surfaced section.
3. **The link pass** (`references/link-pass.md`) - absorbs
   `_workspace-wikilink-finder`'s conventions (conservative bias, unambiguous-repoint-only,
   people/tickets/named-interactions scope) into `kb-conventions.md`'s link-style contract,
   generalised past wikilinks-only to honour `kb.link_style`.
4. **The monthly registry review** (`references/registry-review.md`) and **voice review**
   (`references/voice-review.md`) - new, built directly against `handler-contract.md`'s
   Learning section and `voice.md`'s Periodic review step respectively, since neither
   source skill covered them; this skill is where both are explicitly assigned.
5. **Reaping transient drafts** (`references/draft-reaping.md`) - new, built directly
   against `kb-conventions.md`'s Transient drafts section, which names this skill by name
   as the obligated reaper.
6. **Handler mode `settle`** - new. The hub dispatches one ticked `kb-maintenance` item per
   `handler-contract.md`'s category table; this is distinct from the skill's own scheduled
   settle-the-canvas step (flow step 10), which sweeps its whole Dream log/actions section
   on its own run. `settle` checks real state and either performs the item or names the one
   missing input; it never writes the surface itself.

**Decisions made where the source skills were silent:**
- **Two "settle" mechanisms, kept distinct.** `handler-contract.md` lists `kb-maintenance`
  as dispatching `kb-dream settle`, while `surface-protocol.md`'s own text (carried from
  vault-dream) already has this skill settling its *own* Dream log/actions section on every
  scheduled run. These are not the same thing: one is a per-item hub dispatch for a
  category found elsewhere on the surface, the other is this skill's own housekeeping of
  its own section. Kept both, named distinctly (flow step 10 vs `## Handler mode`), rather
  than collapsing them - collapsing would have made the hub's dispatch either redundant or
  silently different from what `handler-contract.md` describes.
- **Fold proposals are not written into `state.proposals`.** That array's `kind` enum
  (`mapping | suppression_lift`) belongs to `proactive-router`'s own mechanism, opened by
  the router and only dismissed by this skill. A fold proposal is a different kind of
  thing (a skill-behaviour edit, not a category-handler mapping) with nowhere to live in
  that schema, so it stays in the dream note and the canvas only - the same place every
  other Surfaced judgement call lives. See "Open questions" below; this may want its own
  state array in a later version.
- **The registry review's third proposal shape ("a skill-eval pass on a handler")** has the
  same problem for the same reason - no `kind` value fits it in `state.proposals`. Treated
  the same way: a canvas/dream-note-only proposal, not a `state.proposals` write.
- **The stale bound for a transient draft.** Neither `kb-conventions.md` nor the source
  skills state a number. Defaulted to 30 days, conservative and stated plainly in
  `references/draft-reaping.md`, rather than invented silently.
- **The link pass's "unless `profile.kb.link_pass` is `auto`" clause** (task brief item 3) has no
  matching profile key in `profile-schema.md`. Implemented as always-surface (the
  conservative default), never auto-add, with the "otherwise" branch unimplemented until a
  key exists - see the open question below rather than inventing one on this skill's own
  initiative, per `PORTING.md`'s explicit instruction not to invent profile keys.
- **`fold_status` on a memory entry** (`none | proposed | applied | not_needed`) is a field
  this skill adds to its own memory-entry frontmatter, not a new top-level profile or state
  key - `kb.frontmatter_required` still governs the six required keys; `fold_status` is an
  additional field this skill's own notes carry, the same way a Decision Record carries
  `decision_status` beyond the required six. No schema change needed.

**Nothing from either source skill was dropped.** `_workspace-dream`'s Mode B (interactive
session-scoped "what did you learn from this conversation") is out of scope for this port:
it is a different invocation shape (interactive, single-conversation) than anything in this
plugin's scheduled/dispatched model, and nothing in the task brief asks for it - noted here
so it isn't mistaken for an oversight. Its trigger-mechanics section (Stop hook,
SessionStart hook, local `.dream-pending` flag) is Claude Code-specific session-lifecycle
plumbing with no equivalent in this plugin's scheduling model (a cron-like scheduled fire),
so it was not ported; the plugin's own scheduling is out of this skill's scope entirely.

**Open questions for the orchestrator:**
- Should `state.proposals` gain a third `kind` (e.g. `skill_fold` or `skill_eval`) so fold
  proposals and skill-eval proposals can be tracked, tallied and dismissed the same
  mechanical way `mapping`/`suppression_lift` are, rather than living only in the dream
  note and canvas? As built, a fold proposal has no cross-run tracking beyond the memory
  entry's own `fold_status` field and the canvas item's own tick/edit/delete lifecycle,
  which works but doesn't get the 60-day dismissal mechanism `handler-contract.md` gives
  the other two kinds.
- A profile key for the link pass's "surface unless `profile.kb.link_pass` is `auto`" branch (e.g.
  `kb.link_pass_auto_add: bool`) - flagged rather than invented; the skill's default
  (always surface) is conservative and safe either way.
- A profile or `kb.conventions_file`-level value for the transient-draft stale bound, so
  the 30-day default this port assumed doesn't have to live only in this skill's own
  reference.
- `kb.paths.memory` and `kb.paths.drafts` both already exist in `profile-schema.md`'s
  `kb.paths.*` table, so no new path key was needed for either the auto-apply zone or the
  drafts obligation - confirmed rather than assumed, since getting this wrong would have
  meant inventing a key unnecessarily.

**Evals.** None of the three source skills (`vault-dream`, `_workspace-dream`,
`_workspace-wikilink-finder`) ship an `evals/` directory, so step 10 of `PORTING.md` has
nothing to carry forward or re-fictionalise - matching `kb-note`'s port, which is in the
same position. No evals were invented for this port.

**Friction against the shared contracts, reported per the task brief:**
- `kb-conventions.md`'s Transient drafts section states the reaping obligation clearly but
  gives no stale-bound number and no pointer to where one might be configured - see the
  decision and open question above.
- `handler-contract.md`'s category table row for `kb-maintenance` names the handler and
  mode (`kb-dream settle`) but doesn't distinguish it from a section-owning skill's own
  ordinary settle-the-section behaviour on its scheduled run, which `surface-protocol.md`
  separately requires of every delegate-section owner. The two are related but distinct;
  working out that they needed different homes (flow step 10 vs `## Handler mode`) took
  cross-reading both files rather than being stated in either.
- `voice.md`'s "Periodic review" step names `kb-dream`'s monthly voice review but the
  monthly cadence itself (first-full-dream-of-the-month) is only defined by this skill's
  own mode rule, inherited from the base curation skill's incremental/full split - nothing
  in `voice.md` or `handler-contract.md` states that the voice and registry reviews should
  share that same cadence rather than having their own. Assumed they should share it, since
  both are described as "monthly" with no other cadence source given.

## 2026-09-22 orchestrator: the three flagged gaps are now real keys

The build named three values it had to assume, and stated each assumption plainly rather
than burying it. All three are now defined, so the skill reads a key instead of a guess:

- `profile.kb.draft_stale_days`, default 30. The reaping obligation existed in the
  conventions with no number attached, which is how the build ended up choosing one.
- `profile.kb.link_pass`, `surface` or `auto`, default `surface`. The conservative bias was
  the intended behaviour; it just had no switch behind it.
- `state.proposals[].kind` gains `skill_fold` and `skill_eval`, so a behaviour proposal has
  somewhere to live instead of existing only as prose in the dream note.

The monthly cadence shared by the registry and voice reviews is now `budgets.kb-dream.reviews`.

On the fourth kind: `skill_fold` and `skill_eval` are proposals **about behaviour**, and a
tick on one means the user accepted the proposal, not that the system applied it. That
distinction is the propose-only half of this skill's safety split, and the state schema now
says so at the point where a future reader would otherwise have to infer it.

## 2026-09-22 orchestrator: the proposal loop was open at both ends

This skill raised behaviour proposals as prose in the dream note and a checklist line, but
wrote no record into `state.proposals`, because at build time that array's kind enum had no
value for them. The wave 4 gate added `skill_fold` and `skill_eval`, and `skill-eval`'s own
port then noticed the consequence: its unattended path is triggered by an accepted
`skill_eval` proposal, and nothing was ever writing one, so that path could never fire.

Both ends are now closed. This skill writes the record when it raises the proposal, and
`handler-contract.md` documents proposal-driven dispatch, including the `proposal_id` a
handler needs to mark the right proposal settled.

Writing the record is not applying the proposal, and the propose-only split is untouched.
The record says a change has been proposed; a tick says the user accepted it; a human still
makes a `skill_fold` edit. What changed is only that an accepted proposal is now findable.

## 2026-09-25 canvas redesign (1.1.0): every tick means yes, do it

This skill's lines moved to For you as `dream:` lines in the protocol grammar (the old
"tick to have me take this on next pass" form was the one line shape on the board that
broke the grammar), and every one of them is category `kb-maintenance`, so a tick reaches
this skill through the Router's `settle` dispatch. Step 10's self-settling is gone: one
flow, the hub acts on every tick. The webhook and proof-of-life post are gone;
`runs.kb-dream` with a two-line note is the record, and `briefing.expected_runs` is the
proof of life. The registry review no longer raises a `skill_eval` proposal;
`skill-health-check` owns the "output keeps getting edited" signal, which closes the gap
the 2026-09-22 port entry left open by removing the need for the write path rather than
adding it. The monthly pass also prunes `state.ideas` entries for ideas that no longer
exist anywhere.

## 2026-09-28 skill-health follow-up: two process gaps closed

A skill-health-check run scored two skills amber for gaps that belonged to this skill.

- **A writer could defer its log line indefinitely.** Writers stop adding log lines once
  `log.md` passes `kb.log_size_cap_kb.writers`, and this skill is the only rotator, but
  nothing said when it had to rotate. The quiet exit made this worse: a deferring writer
  adds no log entry, so an oversized log looked like nothing had happened. One writer was
  still deferring six dated sections after the last rotation. Now the log's size is part of
  the quiet-exit check, and rotation triggers on the *writers'* cap, on the next dream of
  either mode, backfilling the deferred lines (`references/log-rotation.md`). The
  alternative was for each writer to count its own deferrals and escalate. That was
  rejected: it would put the same counter in five skills to report a problem only this
  skill can fix, while the incremental cadence already bounds the wait to one dream
  interval. A rotation that fails twice escalates through the existing repetition bar.
- **Chronic follow-ups never reached the user.** Pass 5 listed open follow-ups in Flags,
  which nobody reliably reads, and kept no memory across dreams. They now live on a ledger
  in `state.cursors.kb-dream.open_followups`. One still open after three dreams becomes an
  ordinary Surfaced item and a `dream:` line (`references/followup-escalation.md`), whose
  tick reaches `settle` like any other. The threshold is three, not two, so a single busy
  week doesn't escalate. Deleting the line drops the follow-up for good.

## 2026-10-07 state shards

The state page passed 49 KB and a full-body-replace write became unsafe to re-type, so `cursors` and `runs` move to its own shard; the monthly `ideas` prune writes idea-spar's shard. See `shared/state-schema.md`, "Shards".

## 2026-10-09 skill-eval (red health): voice capture runs every dream (1.4.0)

A capture audit found a week of the user's voice corrections stranded: four ledger entries
(39 before/after pairs) never promoted, registers untouched for ten days. Three causes, all
in this skill's text:

- **The review could not run unattended.** Its first step re-sampled chat and mail, which
  is calibration and forbidden unattended, so the knowledge-base-only part - promoting from the
  ledger - never ran either. Split into Part A (ledger promotion, every non-quiet dream,
  knowledge-base reads only) and Part B (re-sample, attended).
- **A failed month waited for the next month.** The trigger was "first full dream of the
  month", and the failed run had already advanced `last_full_dream_at`, so three dreams
  in a row wrote "not due, next November" over a promise to retry. Part B now triggers on
  `last_voice_review_at` being 30+ days old and retries every dream; an unattended run
  flags it and, after 7 days due, raises one `dream:` line.
- **Nothing read the ledger.** The review read `state.voice_edits`, which holds hashes, not
  text. The ledger is now the primary input. The user's ruling sets the bar: auto-promote a
  pattern recurring in 2+ entries, propose singletons for a tick. That makes the
  auto-apply split's first named exception - justified because the evidence is the user's
  own edits - while a verified voice note stays propose-only. `Promoted:`/`Proposed:`
  markers on ledger items keep runs idempotent without a new state key.

Also: registers beyond the base four are discovered, not listed, and a new one is proposed
once 3+ entries fit none; tone feedback in session notes now routes to the ledger, not
memory, so preferences about the user's writing stop landing where nothing steers drafts.

## 2026-10-13 shared lists to their writers' shards (1.6.0)

After the 1.3.0 shards, `items` and `outcomes` still sat in a 27 KB main state page, so
every run that posted a board line had to re-type all of it through a full-body-replace
connector. Runs judged that too risky and skipped it (several unattended runs),
freezing the ledger the hub reads ticks against. Its `dream:` items live in its own shard,
pruned of tags in briefing's `closed`. Its voice-settle verdict on a `reply-draft` or
`kb-note` entry goes into its own shard's `voice_verdicts` rather than onto the other
skill's entry, so each document keeps one writer; an accepted suppression lift is applied
by the hub, which owns `suppressions`. The registry review reads `tally`, `outcomes`,
`suppressions` and `patterns_blocked` from the hub's shard. See `shared/state-schema.md`,
"Shards".

## 2026-10-19 write targeting, clock stamps, pending count (1.9.1)

A skill-eval on a red health check found three corrections across two dream runs. Voice promotion and follow-up escalation, which the same check credited, are untouched.

- **A root `index.md` was overwritten.** One run took an item id from a folder listing,
  wrote `log.md` text through it onto the root `index.md`, and had never read that file, so it
  could only leave a placeholder and ask for a Version History restore. The same wrong-target
  shape put log text into an archive file once before. The skill had no rule against touching the
  root index (that ground rule belongs to `skill-health-check`, not this skill) and needs none,
  since it writes folder indexes every run. The fix is at the cause: a ground rule that a
  full-replace write takes its target from a path lookup and never replaces a file the run
  has not read.
- **`generated.at` ran ahead of the clock** on four runs (by 1 to 4 minutes), each a round, planned time typed instead of read. Step 1 read the clock once at
  wake-up; it now reads it again for every stamp.
- **"10 pending sessions" where there were 5.** Step 2 named no unit, and the queue holds a
  `.meta.json` sidecar beside each `.jsonl` transcript. It now counts transcripts.

## 2026-10-26 a write rule the connector can meet (1.10.0)

1.9.1 said to take an item id "from a lookup of the target path". The SharePoint connector's
path read returns the file's text and no id, so the rule could never be met, and a
run skipped its `log.md` line for exactly that reason; any run with real changes would have
deferred every log line. The rule now names two routes the connector does have: write by
name into the target's folder (replace on conflict), or use an id only after reading that id
returns the same text the run read by path. Same intent as 1.9.1 (never hit a file the run
did not mean), same line count.

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

## [1.18.0] - 2026-12-15

`session-log`'s attended eval asks for a 1-10 rating, what went well and what went less well.
No state, profile or schedule change. Session notes already written keep their old
`Landed · Time · Friction` line and are still read.

### Changed
- **`session-log` eval questions.** One question call, three questions: a 1-10 rating
  (offered as bands, since the question tool caps options at four; a typed whole number is
  recorded as itself), what went well and what went less well, both multi-select with
  suggestions and free text. `## How it went` records `**Rating:** · **Went well:** ·
  **Went less well:**`. Went less well keeps the old Friction options.
- **Readers take both shapes.** `skill-health-check` scores a rating of 6 or lower as
  negative and 9-10 with nothing going less well as positive; older notes keep their
  Landed/Time rules. `kb-dream` treats Went less well as it did Friction, and
  `signal_grep.py` matches the new lines as well as the old, now including old poor
  Landed/Time answers and a `none` picked alongside a real cost, with a unit test.

## [1.17.2] - 2026-12-15

`kb-dream` writes a dream note's Surfaced items as plain bullets. No state, profile or board
change: board `dream:` lines stay checkboxes and are still the only place a tick acts.

### Changed
- **Dream note Surfaced items and fold proposals are plain bullets, not `- [ ]` boxes**, each
  ending with its board tag (and fold id), and keeping the full ask, options and source as the
  lasting record. Unticked boxes in notes read as open to-dos long after their board lines
  closed: 153 had built up across 65 notes, 142 of them already settled. Existing notes are
  left as written.

## [1.17.1] - 2026-12-15

Three accepted `kb-dream` skill folds (fold-261211-1 to -3). Rules only: no state, profile
or schedule change.

### Changed
- **`idea-spar` market lens** labels each place a vendor is ahead of us as a deliberate
  choice, a planned gap or unknown, and leaves whether it matters to the user.
- **`idea-spar` sketches** reuse the screen's existing parts, add nothing decorative, and
  keep the user's and leadership's recorded decisions unless a later decision overrode them.
- **`idea-spar` packs** check who can see a page before republishing to it: a republish is
  live at once to everyone it is shared with.
- **`transcript`** says when a recording covers only part of a meeting, and points at
  decision records elsewhere before anyone concludes a topic was not discussed.
- **`jira-story` and `action-sweep`** keep tracker writes out of subagents; a write the
  harness blocks stops with the exact text for the user (`action-sweep` returns `blocked`),
  never another route or a new permission rule.

## [1.17.0] - 2026-12-11

`action-sweep` finds tracker tags from the tracker app's DM. No state migration: three new
optional cursor keys (`cursors.action-sweep.jira_dm_channel`, `.jira_dm_since`, `.jira_dm_window_days`) and one
optional profile key (`chat.tracker_dm_channel_id`); absent keys mean discover and cold-start.

### Added
- **`action-sweep` source 8, the Jira app DM.** No tool the routine has searches comments
  across issues, but the tracker's chat app DMs the user a notice for every mention. The
  sweep reads that DM in 7-day windows, oldest first (channel read bounded by `oldest` and
  `latest`, up to `chat_pages` pages in all), a `search`-tier subagent returns only the mention notices as rows
  deduped by comment id, and each row is checked with the existing comment-read steps
  (`mention-search-method.md`); an unaddressed one is a `to-do`. The assignee/reporter/watcher
  scope does not apply to these finds. The cursor `jira_dm_since` moves to the end of each fully read window, so a backlog drains in order and a capped run still progresses (the window drops to one day after a capped read). Tag finds dedupe by comment id only.
- **`chat: read channel`** verb in `tool-capabilities.md`, and a note that bot posts need
  bots included in search and come back with empty text there.

## [1.16.0] - 2026-12-11

`kb-dream` and `action-sweep` answer their red health checks. No state migration: one new
optional budget key (`budgets.action-sweep.mention_issues`, default 25); every cursor and
run key keeps its name.

### Changed
- **`kb-dream` takes folder ids from a path listing,** `kb.remote.path_prefix` then the
  folder, never a name search, which returned the skill's own recycle copies and left three
  cloud runs read-only.
- **`kb-dream` reports `partial` when an owed write did not land** (dream note, memory entry
  or log line), led `not written: <what> - <why>`; a quiet pass records `ok`, not `done`.
- **One attended-backlog line.** Files over the writers' cap (index rows, voice ledger,
  the voice re-sample once due 7 days) share one `dream:` line, posted once; its tick effect
  is `tick → kb-dream clears it at the next attended dream`. Nothing is kept in state. A
  `settle` on it re-counts what is owed from the vault: `done` when nothing is, else
  `partial` with the counts.
- **Registry review runs on its own 30-day clock,** any mode, attended or not, as the voice
  re-sample did from 1.4.0. A full dream may fire unattended.
- **Fold sweep.** Each non-quiet incremental run reads up to five older memory entries at
  `fold_status: none` and proposes a fold or settles them `not_needed`.
- **`action-sweep` reads chats oldest-first** from `chat_since`, so a capped run still
  advances the cursor (to the least-advanced of the three searches) instead of holding it
  and re-reading the newest pages. A connector that cannot sort ascending keeps the hold.
- **`action-sweep` reads each issue's comments on their own** (`listJiraIssueComments`, html,
  account id from `data-user-id`), paging issues oldest-first up to `mention_issues`,
  instead of the newest-few, truncated comments a JQL search embeds.
- **`action-sweep` records `partial`** when a cursor stopped short of the run start or a
  source could not be reached, and a line saying a ticket lacks something names the ticket's
  `updated` time; `targeted` mode re-checks the ticket before drafting.
- **`shared/surface-protocol.md`** lists the attended-backlog tick effect under
  `kb-maintenance`.
- **`shared/tool-capabilities.md`** no longer says `getJiraIssue` returns comments (it
  returns a count). New verb `tracker: read comments` (`listJiraIssueComments`; `twg jira
  workitem comment query --issue-id <key>`, per issue); `responseContentFormat` is `markdown`
  or `html`, not `adf`.
- **`shared/state-schema.md` state write rule.** A state or shard page is written with a
  full-body replace (markdown, this run's `snapshotToken`, a `versionMessage`), never in
  `edits` mode, which has no node to anchor to (a cloud `kb-dream` run failed on 11 Dec with
  `granular_edit_unresolved`); `snapshot_stale` re-reads and reapplies once; an oversized
  shard is pruned first, never skipped. `kb-dream`'s state-write lists the prune of its own
  `items` tags in `closed` as a step.

## [1.15.1] - 2026-11-26

### Added
- **Plugin changes must bump the version.** `scripts/version_bump_check.py` fails a pull
  request that changes a file under `plugins/marcketplace/` without raising `plugin.json`'s
  version and adding a matching CHANGELOG heading (tests, evals and `HISTORY.md` exempt). The
  drift check and the claude.ai sync compare only that version, so #41 merged at 1.14.0 and
  never reached the synced copy. CI runs it on pull requests; `RELEASING.md` and the PR
  template list it. No state change.

## [1.15.0] - 2026-11-26

`action-list` is now the attended counterpart of `action-sweep`: it builds on sweep's finds
instead of gathering the same sources again, and a find is never drafted twice. No state
migration: `settled` gains on-board `sweep:` tags, and older versions read it as before.

### Changed
- **`session-log` asks the user how the session went.** An attended log run on the live
  session asks three structured questions (did it land, worth the time, where was the
  friction) and writes the answers, verbatim, as a new `## How it went` note section with the
  skills the session ran (`skills/session-log/references/session-eval.md`). Unattended runs and
  archived transcripts skip it and write no section. `skill-health-check` reads it as a new
  "Session evals" evidence row (one negative attributed eval is amber, two red; Friction
  alone is never negative), and `kb-dream`'s signal extraction counts friction recurring on
  the same skill across two or more notes. No state or new profile key; `skill-health-check`
  now reads `kb.paths.sessions` and is added to that row's readers in `profile-schema.md`.
- **`action-list` build reads every `sweep:` item** (all categories, on the board or off it),
  not just `to-do`s, and extracts only email, the kb, merged pull requests and the delta on
  sweep's sources since its cursors, falling back to the whole window when sweep is stale or
  missed a source. Its own 14-day `from:me` "I owe" search stays, since sweep filters its
  finds for the board. Detail in the new `skills/action-list/references/sweep-handoff.md`.
- **No double drafting.** A find with a live `sweep:` line is ranked in the list and points at
  that line instead of being drafted again.
- **The `search` tier extracts and never judges.** `shared/model-tiers.md` gains
  "Extraction decides nothing": a `search`-tier subagent returns every candidate with its
  quote and link, and every keep-or-drop filter runs on `worker` afterwards. A cheap-tier
  relevance filter once dropped a real tracker tag silently. `token-discipline.md` rule 4
  points at it and puts it under rule 7's protection, and the model-tiers table now lists
  action-list, action-sweep and proactive-router.
- **`action-sweep` filters on `worker`, not in its extractors.** The chat-canvas source
  (which to-dos plausibly need a tracker reply or ticket) and the commitments source (which
  statements are promises with a concrete object) used to ask the extractor to return only
  what qualified. Both extractors now return every candidate, quoted, and the skill applies
  those filters, and the "keep only" rules for waiting threads and unanswered mentions, on
  `worker`. A sweep may cost a few more output lines per read; no new reads.
- **`settled` covers on-board `sweep:` items.** `briefing` closes such a line as
  `done · verified by action-list` (a close, never a deletion), `action-sweep` never re-posts
  it, and `proactive-router` does not dispatch a tick on it.
- **`idea-spar` vets what the user states as fact and what was already said.** Each lens carries
  a "Your claims" line where it has evidence on one (supported, not supported or settled elsewhere, with the source),
  and the pack lists every claim, "not checked" included. After the challenge lens, a one-off
  prior-statement sweep (ideas and tracker comments, chat, email, notetaker transcripts)
  feeds the known packet, each source degrading to "couldn't check"; a prior statement the
  evidence overturns is a finding. The market lens proves provider behaviour from primary
  sources (the load-bearing quote re-fetched by the main session, public datasets counted),
  and the reality lens reads the remote default branch after a fetch and spot-checks
  subagent `path:line` claims. The pack is written in the `exec_update` register and judged
  by whether the user understands it as if they wrote it. The description gains
  investigation triggers. `jira-story` is deliberately unchanged. No state migration: no
  new state keys or profile keys.
- **The starting AI-patterns avoid-list is neutral.** `shared/voice.md` no longer seeds
  Australian English spelling: the seed holds only AI tells any reader would flag, and a
  spelling variant is now a register trait learned from the user's own samples. Existing
  avoid-lists in a knowledge base are untouched (entries are only ever removed by the user).
  idea-spar's pack takes its hedges from the user's register rather than example words.

### Fixed
- **The router dispatches one `idea-spar` `decide` per idea per run.** Two ticked options on
  the same idea (for example FIG-204) used to start two handlers in parallel, each reading and
  then replacing the one decision log, so one line could be lost while both reported `done`.
  The oldest tick goes; the others stay ticked and go next run, like lines beyond the dispatch
  cap. No state change. New router eval `13-one-decide-per-idea` covers it.
- **`idea-spar` decide mode no longer overwrites the wrong note.** On a full-replace kb
  connector it reads the log by path and writes it back by name (into its folder, replacing
  on conflict), as `kb-dream` already does, so a write can't land on another note; an item
  id is used only where the connector can't write by name, and only once reading it returns
  the same text, else `blocked`. The log name is pinned to lowercase, a new log is created
  with its first line in one create that fails on conflict, a conflict (a sibling handler got
  there first) reads and appends, and a newly created log gets its folder `index.md` row and
  a `**Creation**` log line. The
  "a kb write is additive and reversible" claim is gone. Prompted by one handler replacing an
  unrelated idea's research note with another idea's decision log.
- **The decision question reaches decide mode.** The Next watch stores each option's
  question as `items.<tag>.question` (new optional field in `shared/state-schema.md`), and
  decide mode reads it there. Options written before this keep the existing `partial`
  ("question not matched"); no backfill.

## [1.14.0] - 2026-11-10

The scrub check is now enforced: it covers the whole repository including `profiles/`, and it
fails rather than passing on built-in shapes alone when no denylist is loaded. Worked examples use
the fictional Northwind Logistics throughout. No state migration; two renames keep their old
spelling as an alias.

### Added
- `scrub_check.py --require-denylist`: exits 2 when no denylist loaded, so a run on built-in
  shapes alone is never a pass. CI uses it. A built-in WARN for bare 9-10 digit wiki page ids.
- `scripts/test_scrub_check.py` (stdlib, offline): the exit-2 rule, a denylist hit failing,
  `profiles/` scanned, `.claude/`, `.git`, `node_modules`, `*.local.*` and the denylist files
  skipped. Runs in CI.
- `RELEASING.md`, a runtime checklist every PR answers before merge (cloud routines, synced copy,
  local scripts and tasks, profile and state, existing content, rollback), and
  `.github/pull_request_template.md` carrying it.
- `scripts/runtime_refs.py` (read-only, stdlib): lists the skills, profile keys and env vars a
  diff removes and greps `~/.claude/scripts`, `settings.json` and `skills` for them. Unit test
  `test_runtime_refs.py` runs in CI.

### Changed
- **Scrub scope.** CI, `RELEASING.md`, `PORTING.md` and the README run `scrub_check.py .
  --require-denylist` over the whole repository, not `plugins/` alone, and `profiles/` is no
  longer skipped. The PR template asks for the `denylist: <path> (N patterns)` line.
- **`customer.via`** replaces `customer.reseller` as the field naming the partner or channel a
  customer buys through. Every reader accepts either key (`via` wins); `kb-dream` writes only
  `via` and renames a legacy key when it refreshes the note. A channel partner is never
  auto-created as a customer note.
- **`kb.kind: obsidian_typed`** names a markdown-folder knowledge base. Any `kb.kind` beginning
  `obsidian_` is read as `obsidian_typed`, so an existing profile needs no edit.
- Worked examples, eval personas and rubric text use Northwind Logistics (freight, routing,
  telematics, billing); ticket keys are `FLT-` / `FIG-`. Runtime text says "knowledge base"
  for the user's own notes store.
- `kb_health_metrics.py`: the default `--lookup-pattern` is now `(?i)vault|knowledge|(^|__)kb[-_]`
  (pin your own with `budgets.kb-dream.health.lookup_pattern`), and the folders it leaves out of
  the reuse count are the `--inbox` and `--dreams` folders it is given, plus `.utility`, `.obsidian`,
  `.git` and `node_modules`.
- CHANGELOG and HISTORY wording is kept general; the technical substance is unchanged.

### Removed
- The porting-provenance table in `shared/profile-schema.md` (porting is done; `PORTING.md`
  keeps the procedure) and the source-skill citation in `shared/kb-conventions.md`.

## [1.13.0] - 2026-11-09

Customer context lived across meeting notes, memory entries, drafts and session logs, and every
customer-facing task (a reply, a list, a ticket, a spar) re-assembled it. Each customer or
prospect with two or more notes in the knowledge base now gets one living note that `kb-dream`
keeps current and the drafting skills read first. Nothing is added to the board. The profile gains
one optional key and the state gains optional keys in `kb-dream`'s shard.

### Added
- **Customer living notes.** `shared/customer-notes.md` is the single contract: path
  (`<kb.paths.customers>/<slug>.md`), `type: Customer` frontmatter, seven sections in order
  (Where things stand, What they want, Open promises, People, Timeline, the user's own notes,
  Sources), `aliases:` and `customer.evidence_through` in the frontmatter, and ownership by
  section: each machine section carries a comment saying `kb-dream` rewrites it, the user's section is
  authoritative (read first, never contradicted, never written), and a note whose `generated.by` is
  a human is append-only with proposals in the dream note. `session-log` does not write these notes.
- **`kb-dream` step 5a, "Refresh customer notes"** (`skills/kb-dream/references/customer-notes.md`).
  Qualifies a customer at 2 or more notes naming it in tags or title, refreshes or creates notes
  from evidence newer than each note's own `customer.evidence_through`, stalest first, after draft
  reaping and within the reads that pass has left (`budgets.kb-dream.customers_per_pass`, default 3);
  the rest wait for the next pass. Resellers and partners are listed for the user's say-so, never
  created. Works the same locally and in the cloud routine (only `kb: search/read/write`; no shell, no
  per-note state). Never on a health-only run or a quiet exit. Candidates are chosen from the
  `Customers/index.md` columns (`Aliases`, `Evidence through`) before any note is read, the oldest
  unread evidence is read first and `evidence_through` is the newest date actually read, the prior
  note text is copied to the dream recycle folder before a rewrite, and an uncited line in a
  machine section (hand-typed) is kept and listed in the dream note. To take a note over set
  `generated.by` to `human:<you>`; to hand it back set it to `kb-dream`.
- **Readers.** `reply-draft`, `action-list` (list building, `references/i-owe.md`,
  `references/one-to-one-prep.md`), `jira-story` and `idea-spar` read the named customer's note once
  first, as context, resolved through `Customers/index.md` aliases (two extra reads: index, then
  note); a missing note changes nothing. A note's
  `We owe` lines are extra I-owe candidates, verified against their source; only the user's own
  promises get the ranking boost.
- **Profile:** `kb.paths.customers` (optional; default `Customers` if that folder exists, else the
  feature is off) and `budgets.kb-dream.customers_per_pass`.
- **State:** `cursors.kb-dream.customers_refreshed_at` (discovery of new customers only) and
  `cursors.kb-dream.last_health_values_at`, in `kb-dream`'s shard. No migration: an existing
  `Customers/` note is refreshed normally, and a missing `evidence_through` means refresh on its first pass.
- `skills/kb-dream/scripts/test_kb_health_score.py`, run in CI.

### Operational notes
- Update the claude.ai plugin and restart Claude Code promptly after merging: the local 10:00
  health-only job runs the synced copy, and an old copy would keep dropping `learning.confirmed_repeats`.

### Fixed
- **A health-only `kb-dream` run no longer drops `learning.confirmed_repeats`.** It adjudicates no
  repeats, so the scorer returned no value and `last_health_values` lost the previous one. Any
  value a run did not measure is now carried forward unchanged for up to 30 days (`carried` in the
  scorer's output, dated in `last_health_values_at`; not graded, so it never moves the overall tag).

## [1.12.0] - 2026-11-04

The board is for decisions, and every line says what its tick does. The owner works in attended
sessions and through `action-list`, rarely from the board, and "is forever forgetting what a tick
will do"; the board had grown to about 200 lines, with real decisions mixed in among plain
to-dos whose tick dispatched nothing. The plugin's three runtimes also drift apart (cloud
routines run `main`, claude.ai's copy updates on its own, the locally synced copy could lag
releases unnoticed), and promises the user made to people were easy to lose. Nothing is
added to the profile; the state gains optional keys and one migration row.

### Added
- **Tick effects.** Every line a skill writes to For you or Ideas ends with ` · tick → <effect>`:
  `tick → drafts a reply (nothing sent)`, `tick → drafts the ticket (2nd tick files it in
  Jira)`, `tick → kb-dream applies the fix`, `tick → records your choice; siblings close`. The
  form and a category-to-effect table are in `shared/surface-protocol.md` ("The tick effect"),
  derived from `handler-contract.md`'s categories; a two-stage action says which stage the tick
  is. Owners: `action-sweep`, `briefing`, `kb-dream`, `skill-health-check`, `idea-spar` and the
  hub (second-tick, next-action and mapping-proposal lines). The hub strips the effect from the
  text it hands a handler only when it is exactly the one the owner wrote; a changed effect is the
  user's edit and is passed on. A line the user adds keeps its wording and gets the effect in the
  hub's `classified` sub-line. Each owner backfills the effect on its own old untouched lines once
  (`cursors.<skill>.tick_effects_backfilled`). The board header's second line now reminds the user of this.
- **Version drift check.** A SessionStart hook, `scripts/version_check.py`, compares this copy's
  `plugin.json` version with `main`'s (`gh api`, else raw.githubusercontent), caches the answer
  for 12 hours in `~/.claude/marcketplace/version-check.json` and, when this copy is behind,
  prints `marcketplace: this machine runs X, main is Y. Update the plugin on claude.ai, then
  restart Claude Code.` It is silent on no network, no `gh`, any error, a copy that is ahead of
  `main`, `MARCKETPLACE_VERSION_CHECK=0` and `MARCKETPLACE_HEADLESS=1`, and never blocks a session
  start; a failure stamp is cached (per repo) before the lookup, so a stalled lookup still backs
  off. Tests: `scripts/test_version_check.py` (stdlib unittest, offline).
- **Run version stamps.** `runs.<skill>.version` is the `plugin.json` version the run read
  (`onboarding.md` step 6; `unknown` if unreadable). `briefing`'s Runs block adds `runs on mixed
  versions: <skill> X, <skill> Y (newest today: Z)` when a day's runs differ.
- **`action-list`: an "I owe" section and 1:1 prep.** `build` leads with what the user told
  people they would do (who, what, promised when, age in business days, link), from chat, tracker,
  meetings, session-note open threads and `action-sweep`'s to-dos, and ranks an owed row above
  another of equal urgency (only the user's own promises earn the boost; asks of the user are a
  separate "Waiting on you" table). A new `prep` mode ("prep my 1:1 with Tomasz") writes a short note:
  what is owed each way, their open asks, items carried from earlier 1:1s and recurring themes.
  Cost: one extra state read (`action-sweep`'s shard), up to 3 pages of one `from:me` chat
  search over 14 days, and at most 10 verification reads (the rest are listed `unverified`). References `i-owe.md` and `one-to-one-prep.md`.

### Changed
- **Decisions only.** A line is on the board only if its tick causes an action. `action-sweep`'s
  `to-do` finds no longer become board lines: they are `state.items` entries with `on_board:
  false`, still deduped against and read by `action-list`, named in one line in the briefing
  message, and pruned 30 days after they left the board (`off_board_at`) or once `action-list`
  records them done in its `settled` list. `rb:`, `feed:`, `term:`, `dream:`, `shc:` and idea options
  stay (their ticks investigate, promote, settle, queue or record a choice); `shc:` is the
  ambiguous case, kept with an effect that says nothing runs now.
- **Migration 1.11.0 to 1.12.0.** In its ordinary run `briefing` takes untouched, unticked
  `sweep:` to-do lines off the board (recorded in `off_board` in its shard; the entries stay; its
  Closed line names every tag moved) and appends tick effects to its own `rb:`, `term:` and
  `feed:` lines. Each other owner appends the effect to its own old untouched, unticked lines
  once, on its first 1.12.0 run that settles them; user-added lines and ticked or edited lines
  are never touched. `installed_version` becomes 1.12.0.
- The Closed log drops an unchanged effect from `<original text>`. A deletion check (the hub's
  and briefing's) skips an off-board to-do: no suppression, tally or `patterns_blocked`.

### Operational notes
- **Nothing to repoint.** No script, routine prompt or profile key changes. The hook ships in
  `hooks/hooks.json`; the local copy only gets it when claude.ai's copy updates and Claude Code
  restarts, which is the exact lag the check reports from the next release on.
- The first `briefing` run after 1.12.0 rewrites the header and runs the migration; the first
  `action-sweep` run after it marks the moved to-dos `on_board: false`.

## [1.11.0] - 2026-11-03

Three skills and one router step are removed, following the usage evidence of Oct-Nov 2026: the
user works in attended sessions and through `action-list` and `action-sweep`, not by emoji-reacting
in Slack or ticking the board. `vault-pulse` scored red five runs on one number with no action,
`idea-ticket` rarely ran, `kb-note` had almost no runs, and `kb-dream`'s
follow-up escalation was the main source of board bloat. Fifteen skills become twelve. Nothing is
added to the profile or the main state document; keys are retired (profile) and a migration row is
added (state).

### Removed
- **`vault-pulse`** folds into `kb-dream`, which now ends each pass with a one-line knowledge-base
  health verdict (green, amber or red, and why) in `runs.kb-dream.health`. Final HISTORY note: its
  measures (freshness, capture, reuse, consultation, unapplied learning) moved to
  `kb-dream/references/kb-health.md` with the two scripts, ported as `kb_health_metrics.py` and
  `kb_health_score.py`, plus the Inbox-age signal; the open-follow-ups signal, the heartbeats,
  the log file, `run_pulse.py` and the SessionStart reminder `pulse_reminder.py` (and its
  `hooks.json` entry) are gone. The briefing's `pulse` line is now `kb health`. Retired keys:
  `budgets.vault-pulse` (read as an alias of `budgets.kb-dream.health`) and
  `briefing.expected_runs.vault-pulse` (the overdue rule skips a key naming a skill that is not
  installed). Its shard (`runs.vault-pulse`, `cursors.vault-pulse`) is ignored; no need to delete
  the page.
  - **`kb-dream health`.** The scheduled dream is a cloud routine with no `kb.local_root`, so the
    verdict comes from a new health-only invocation, `/marcketplace:kb-dream health profile=<ref>
    unattended` (measure and record only; no curation, board lines or dream note). **The local
    scheduled task must be repointed:** `~/.claude/scripts/vault-pulse/run-vault-pulse.ps1` must
    call `/marcketplace:kb-dream health ...` instead of `/marcketplace:vault-pulse`, and should set
    `MARCKETPLACE_HEADLESS=1` so the run's own session is not archived. `remind-vault-pulse.ps1`
    and the `VAULT_PULSE_REMIND_*` settings can be removed. `VAULT_PULSE_RUN=1` is still honoured
    by `scripts/archive_session.py` for one release, deprecated.
- **`idea-ticket`** folds into `jira-story` as **idea mode**. Final HISTORY note: its ideas-board
  ticket format, "Cut the AI tells" list, audit rubric, worked example and seven-step flow moved
  to `jira-story/references/idea-ticket-*.md`; the hub category `ticket-idea` dispatches to
  `jira-story` (`draft`, then `file` after a second tick). `budgets.idea-ticket` is now
  `budgets.jira-story` (the old name is read as an alias).
- **`kb-note`** folds into `session-log` as **capture mode**. Final HISTORY note: its one-note
  capture flow, dead-source rule, decision-versus-reference rule, template and worked example moved
  to `session-log/references/capture-*.md`; the hub categories `kb-doc` and `summarise` dispatch to
  `session-log` (`capture`). `voice_edits` moves with it (see Changed).
- **`proactive-router` no longer sweeps chat reactions or saved messages.** Removed: the sweep and
  classify-new-hits steps, `chat.starter_emoji`, `chat.include_saved_items`,
  `budgets.proactive-router.searches`, `cursors.proactive-router.last_scanned`, the `hasmy:` and
  `is:saved` search forms, and the sweep-only evals (`01`, `21` to `25`). It still reads the board
  and acts on every tick, and still classifies a line the user adds. Existing `pr:` lines and ticks
  on them behave as before.
- **`kb-dream` follow-up escalation** (the "settle the follow-up open N dreams since ..." `dream:`
  line and the `cursors.kb-dream.open_followups` ledger). Pass 5 lists open follow-ups once, in
  the dream note's Flags. Existing escalated lines still settle and still close or expire normally.

### Changed
- `kb-dream`'s description and opening paragraph state its purpose: the knowledge base is the first
  port of call for the AI harness, and each pass is judged by whether it makes the vault easier for
  an agent to find and trust. The passes that stay are untouched.
- Handler tables (`shared/handler-contract.md`, the router's `references/categories.md`),
  `shared/state-schema.md`, `shared/profile-schema.md`, `shared/tool-capabilities.md`,
  `shared/voice.md`, `shared/model-tiers.md`, `README.md`, `docs/skill-flow.md`,
  `profiles/example.md` and `skill-health-check`'s evidence notes follow the new names.
- **State migration 1.10.4 to 1.11.0** (`shared/state-schema.md`): `session-log` writes new
  `voice_edits` entries only to its own shard; the `kb-note` shard is frozen (read-only, never
  written again) and readers read `reply-draft`'s, `session-log`'s and that shard, deduplicated by
  `tag`. `briefing` rewrites any `registry` handler naming `idea-ticket` or `kb-note` to
  `jira-story` or `session-log`, keeping `mode`; until it has, any handler name in the registry,
  a sub-line or `outcomes` that names a retired skill reads as its replacement, so an in-flight
  `file` second tick still files.
  `kb-dream` drops `open_followups` and adds `last_health_values` on its next shard write.

## [1.10.4] - 2026-11-03

A line whose latest sub-line was `partial`, `blocked` or a router `queued` note stayed open for
ever (lines weeks old were still open). State shape is unchanged; one optional
profile key is new.

### Added
- `briefing` closes such a line as `expired · no activity for 5 business days` when no newer
  sub-line has followed for `briefing.stale_after_business_days` (new, default 5, `0` disables)
  business days: Mon-Fri in `org.timezone`, counted from the latest sub-line's date to the run
  date, public holidays not treated specially. `needs your tick`, no-sub-line, To-do and `term:`
  lines never expire. Expired tags go into `closed`; the "Since last briefing" block names them.
  `shared/surface-protocol.md` "Closing" carries the rule.

### Changed
- An option whose sibling closed as `expired` closes `not chosen`, like one whose sibling closed
  `done`, so an expired idea-decision option closes its group.

## [1.10.3] - 2026-11-03

From a skill-health-check run. State shape is unchanged; one optional budget key is new.

### Fixed
- `action-sweep`: the three chat sources read page 1 only. They now read until a hit predates
  `chat_since` or `budgets.action-sweep.chat_pages` (new, default 3) pages; a capped run leaves
  `chat_since` where it was and notes "chat capped at N pages" so the next run retries.
- `proactive-router`, `action-sweep`, `kb-dream`, `idea-spar`: shards created at 1.3.0 never
  seeded, so briefing's 1.6.0 migration deferred every run. Each skill's state write now names
  the seed step, and `briefing`'s `references/migration.md` says "on every write", matching
  `state-schema.md`.
- `idea-spar`: stamped `last_run_at` and `roadmap_checked_at` as UTC. Now `org.timezone` with
  its offset, and the JQL `updated >=` date is wall-clock time in `org.timezone`.
- `session-log`: never wrote `runs.session-log`. Step 8 now writes it every run in the standard
  shape.

### Changed
- `notetaker.service` may be `none` (`shared/profile-schema.md`, `tool-capabilities.md`,
  `onboarding.md` step 4). `action-sweep`, `briefing` prep lines and `action-list` skip the
  source silently: no ToolSearch, no "couldn't reach" note, no fast-fail or ask.

## [1.10.2] - 2026-11-02

From a queue drain (a Teams recording transcribed, then queued sessions written
up) and the open `kb-dream` fold. Nothing here changes state.

### Fixed
- `scripts/pending_sessions.py`, `scripts/archive_session.py`: a `/marcketplace:session-log` typed
  as a slash command is a `<command-name>` echo in a user message, not a Skill tool call, and the
  sweep only counted the tool call, so a session that had written itself up was queued again.
  `assess` now counts both. SessionEnd had no coverage check at all: it now runs the same
  `assess` and, when a session-log run covers everything substantive, archives straight to
  `archive/` (sidecar `covered_by`) instead of `pending/`. Unsure still queues it. Two of three
  sessions in one drain were already covered.
- `skills/session-log` (`SKILL.md`, `references/pending-sessions.md`): `python3` can be the
  Windows Store stub ("Python was not found"), so the read-transcript commands failed on that
  machine. They now probe as the hooks do (`P=python3; $P -c '' 2>/dev/null || P=python`).

### Changed
- `scripts/read_transcript.py`: a "Session-log coverage" block in the digest says when a
  session-log run is inside the session, how much came after it, and what to do (archive without a
  note, or write the tail only). Silent when there is no run.
- `skills/transcript/SKILL.md` Step 5, `references/page-scripts.md`: each batch is written with the
  file-write tool, not a shell heredoc (apostrophes broke the heredoc in two runs); the tool's own
  label between batch results is named and stripped; each batch is checked by prefix checksum at
  every 950-character boundary as well as by length, which finds the bad slice (a 4-character
  error in one batch); Step 4 says the page can lose `window.__TX` mid-run and a re-harvest rebuilds
  the same text.
- `skills/kb-dream/references/curation-passes.md` pass 1: also fill missing
  `kb.frontmatter_required` keys on every other inbox note, never a `verified` one. This is
  `fold-261002-1`, drafted by a `kb-dream` pass from the user's standing instruction.

## [1.10.1] - 2026-10-26

Two folds `kb-dream` proposed from the knowledge base's memory and the user accepted on the
board (`dream:260115-4`, `dream:260126-1`).

### Changed
- `shared/voice.md` "The edits ledger": an entry's After side is the artefact the user actually
  sent or kept, read from where it landed (Sent Items, the posted message, the saved file), never
  an intermediate paste, and the entry names it. Can't read it: a `Said:` item or nothing.
- `skills/transcript/SKILL.md` Step 5: after each batch the file's character count must equal
  `min(chars, 8550 * batches)`; a shortfall is re-pulled by offset and patched. A Haiku subagent
  dropped 16 characters that the timestamp check missed. The heredoc's trailing
  newline per append is named as a defect.

## [1.10.0] - 2026-10-26

From a whole-system troubleshoot: the session queue had stopped draining (no recent session notes,
vault-pulse red several runs), the Router was dropping ticks, and two scheduled runs had
failed without anyone hearing. Each fix is at the cause.

### Added
- `skills/session-log/scripts/run_session_log.py` - drains the pending queue headless for a
  scheduler; skips when the queue is empty, records each run in `last-drain.txt`, sets
  `MARCKETPLACE_HEADLESS=1`. `references/hooks-setup.md` gains "Draining on a schedule".

### Changed
- `scripts/archive_session.py`, `scripts/pending_sessions.py`: one pending copy per session (a
  newer copy replaces the older, carrying `tail_after`); the sweep's tail starts at the last
  `archive/` copy only; SessionEnd skips a re-opened session with no new user turn; a run with
  `MARCKETPLACE_HEADLESS=1` is not archived, and the sweep skips headless
  `/marcketplace:<skill> ... unattended` sessions. Each queued copy keeps `queued_since`.
- `scripts/pending_sessions.py`: the backlog nudge counts sessions and, past 5 sessions or 3
  days, tells the session to offer the drain instead of waiting to be asked.
- `skills/vault-pulse`: `capture.pending` counts sessions, with the file count beside it.
- `skills/proactive-router/SKILL.md`: reads every state shard as an explicit step, acts on every
  tick outside To-do whatever its prefix, settles a tick by its sub-line or `outcomes` entry and
  never on a previous run's word, asks to confirm ticks older than 14 days, and does not take the
  quiet exit while a ticked line lacks a sub-line.
- `skills/kb-dream/SKILL.md`: the full-replace target rule names routes the connector supports
  (write by name, or an id verified by reading it back); 1.9.1's "path lookup" returned no id.
- `shared/onboarding.md`: a run that cannot reach its state document re-checks for the wiki tool
  and, when the profile and a chat tool are available, posts the failure to the fallback channel.
- `skills/briefing/references/migration.md`: a deferred 1.6.0 migration records its numbers.

### Fixed
- `scripts/read_transcript.py`: writes UTF-8, so a Windows console no longer crashes it.

## [1.9.1] - 2026-10-19

`kb-dream` write safety, from a skill-eval on its red health check. Voice promotion and follow-up
escalation are unchanged.

### Changed
- `skills/kb-dream/SKILL.md`: a ground rule that a full-replace write takes its target from a path
  lookup (never an item id from a folder listing), never replaces a file the run has not read, and
  is restored from that read in the same run if it does not read back right.
- `skills/kb-dream/SKILL.md`: step 1 reads the clock again for every `generated.at` at the moment of
  the write, never a round or planned time; step 2 counts pending sessions as one per `.jsonl`
  transcript, not its `.meta.json` sidecar.

## [1.9.0] - 2026-10-16

`vault-pulse` can now be scheduled and its misses noticed. The first real unattended run worked
end to end (exit 0, a log entry and its own state
shard) and exposed three gaps this release closes: nothing to run it headless, nothing to tell
the user in a session when a run was missed, and the run's own session being archived into the
write-up queue.

### Added
- `skills/vault-pulse/scripts/run_pulse.py` - runs the skill headless from cron, launchd or Windows
  Task Scheduler. Resolves the profile ref the way onboarding does, takes the allowed tools from
  `--allowed-tools` or `VAULT_PULSE_ALLOWED_TOOLS`, and writes the outcome (exit code, duration,
  output) to `last-run.txt` beside the pulse log so a failed run leaves evidence.
- `scripts/pulse_reminder.py` and a second SessionStart entry in `hooks/hooks.json` - reminds the
  user in a session when no pulse log entry is dated today. Opt-in: silent unless
  `VAULT_PULSE_REMIND_AFTER` is set; configurable days; throttled to once every two hours; quotes
  `last-run.txt` when the scheduled run failed. Reads the log, not state, so it works when state
  is unreachable.
- `skills/vault-pulse/references/scheduling.md` - cadence and the matching `expected_runs` value,
  the Task Scheduler and cron setup, the headless permission list, and the one-time shard step.

### Changed
- `scripts/archive_session.py` skips a session started with `VAULT_PULSE_RUN=1` (the scheduled
  pulse), so it is no longer queued for write-up on every run.
- `vault-pulse/SKILL.md` and the profile schema note weekdays as a supported cadence, with
  `expected_runs.vault-pulse` of 3 (9 stays right for weekly).

## [1.8.0] - 2026-10-13

A new skill, `vault-pulse`, that answers the question no other skill asks: is the knowledge
base still compounding? The user runs `session-log` all the time and rarely opens the vault,
and every silent failure so far (the broken archive hook, the unpromoted voice ledger, a gap
in dream runs) was found by an audit, not an alert. The pulse measures behaviour weekly and
the briefing carries the verdict, so the user does not have to look.

### Added
- `skills/vault-pulse/` - `SKILL.md`, `HISTORY.md`, three references (signals, scoring, log
  format) and two stdlib scripts: `pulse_metrics.py` (read-only measurement of freshness,
  capture, reuse, consultation, unapplied learning and backlog) and `score_pulse.py`
  (table-driven scoring, thresholds overridable in the profile). A signal that cannot be
  measured is never green. It writes one log entry under `kb.paths.utility/vault-pulse/` and
  one `runs.vault-pulse` record; it never posts, never writes to the board and never edits a
  note. Its capture audit reuses `scripts/pending_sessions.py`'s own definition of a
  substantive session.

### Changed
- The briefing's Runs block reports `runs.vault-pulse` once after each run, and on every
  briefing while the verdict is amber or red (`skills/briefing/references/`).
- `briefing.expected_runs` gains `vault-pulse: 9` in the example profile and the schema, so a
  pulse that stops is named overdue; `budgets.vault-pulse` is optional.
- State: `cursors.vault-pulse.last_values` (the trend) and the `vault-pulse` shard; a
  1.7.0 to 1.8.0 migration row records that nothing in the main document changes.

## [1.7.0] - 2026-10-13

Two new direct skills, ported from standalone skills and made organisation-neutral.

### Added
- `skills/jira-story/` - refines an existing story's acceptance criteria, or drafts a new
  story from a one-line idea, using a context-blind review pass filtered against what is
  already decided so only genuinely open questions reach the user. It inspects the connected
  tracker for the ticket conventions in use (summary style, labels, fields, acceptance
  criteria format) instead of hardcoding any. Direct only.
- `skills/transcript/` - extracts the full text transcript of a Teams meeting recording
  from a SharePoint or Stream link through the user's signed-in browser. Direct only.

## [1.6.0] - 2026-10-13

A new direct skill, `action-list`, for the stretch of a day the board does not cover:
sitting down to clear a block of work. It builds a ranked, time-boxed list with ready
drafts into the knowledge base inbox, works a list item by item with the user, and closes
it on their word. This release also carries the organisation-literal clean-up below.

The repository carried its source organisation's private data in two places that the scrub
check could not see: the check's own pattern table, and the notify guard's hardcoded
deny-list. This release moves both out of the repository without weakening either check,
and finishes generalising the porting notes.

### Added
- `skills/action-list/` - `SKILL.md`, `HISTORY.md` and four references (list format,
  working an item, closing a list, a worked example against `profiles/example.md`).
  Direct only: no `## Handler mode`, never writes to the board, never dispatches a handler,
  never sends a message, and gates every tracker write, push and pull request on its own
  yes. Lists are transient drafts under `kb.paths.drafts`, so inbox triage leaves them be.
- A `codehost` tool category with one read verb, `codehost: list merged pull requests`
  (`shared/tool-capabilities.md`, `shared/profile-schema.md`, `profiles/example.md`).
  Optional. Served by the `gh` CLI, added to "Local CLI first" and to the onboarding probe
  (`gh auth status`); there is no connector, so without `gh` it degrades.
- Built-in WARN shapes `onedrive-path` (`OneDrive - <org>`) and `tracker-custom-field`
  (`cf[...]`, `customfield_...`), replacing the organisation-specific FAIL patterns that
  covered the same ground.
- `cursors.action-list` in `shared/state-schema.md`, and a 1.4.0 to 1.5.0 migration row
  (no change to the main document; the skill creates its own shard).
- README skill table row and a node in `docs/skill-flow.md`'s "your day" band.

### Changed
- `scrub_check.py` keeps only organisation-neutral shape patterns in the repository. The
  organisation's real names, ids, keys, vendors and codenames load from a gitignored
  `scripts/scrub_denylist.local.txt` (or the file named by `SCRUB_DENYLIST`), with
  `scrub_denylist.example.txt` documenting the format. The first line of output says which
  denylist loaded, or that none did; a named-but-missing or malformed denylist exits 2
  rather than silently checking less. `--list-patterns` shows each pattern's source.
- `guard_notify_channel.py` takes the blocked channel ids as trailing arguments (the caller
  passes every `profile.chat.tracker_feed_channels.*` id, per `shared/notify.md`) plus an
  optional `NOTIFY_BLOCKED_CHANNEL_IDS` environment variable, instead of two channel ids
  written into the script. Check order is unchanged: deny-list first, then exact allowlist
  match. See `skills/briefing/HISTORY.md`, 2026-10-12.
- CI (`ci/validate.yml`, `.github/workflows/validate.yml`) loads the denylist from the
  `SCRUB_DENYLIST` repository secret when it is set.
- `PORTING.md`, `docs/plans/canvas-redesign-issues.md`, `shared/profile-schema.md` and
  `skills/briefing/HISTORY.md` speak of "the source organisation" and role words; no
  organisation, repository, product or person name from the source install remains.
- `shared/onboarding.md` probes for `gh` alongside `twg`.

## [1.5.0] - 2026-10-13

The 1.3.0 shards moved `runs` and `cursors`, but `items` and `outcomes` stayed in the main
state document. Every run that posts a board line must add an `items` entry, so every such
run had to re-type the whole 27 KB main page through a full-body-replace connector. Runs
judged that too risky and skipped it, so the ledger the hub reads ticks against froze and a
skill's own board line risked being read as a request the user added.

### Changed
- `items`, `outcomes` and `voice_edits` entries live in their writer's shard, and the hub's
  `tally`, `suppressions` and `patterns_blocked` in the hub's shard. Every skill has a
  shard. Readers union the main document and every shard, entry by entry, the shard's copy
  winning; a main-document copy counts only until a shard holds it. A routine run now
  writes one small page; the main document keeps only keys written on rare, user-driven
  events (`glossary`, `nicknames`, `registry`, `proposals`, `machines`, version keys).
  `shared/state-schema.md` gains a "Which write touches which page" table.
- Briefing no longer prunes other skills' `items`. It records each tag it closes or removes
  in `closed` in its own shard; owners prune their own entries on their next write, and a
  tag in `closed` reads as closed, never as deleted.
- kb-dream records its voice verdict on another skill's `voice_edits` entry in its own
  shard's `voice_verdicts`; an accepted suppression lift is applied by the hub, which owns
  `suppressions`. One writer per document, bar kb-dream's existing monthly `ideas` prune.

### Added
- The 1.6.0 to 1.6.0 migration, run by briefing: owners seed their own shards on their
  first write; briefing creates missing shards (shard first), then adds their pointers and
  removes everything now held in a shard in one shrinking write (pointer and cleanup
  together). It never re-types more than it removes, except on a page under 10 KB, and is
  idempotent. See `skills/briefing/references/migration.md`.

## [1.4.1] - 2026-10-11

### Added
- A hooks module (`hooks/register.ts`) beside the two classic session-log hooks. In this
  release it only observes and refuses nothing: it records whether a run is unattended and
  which skill it runs, which subagents are hub dispatches (handler, mode, tool-call
  budget), the profile's notify, feed and surface ids, and each state document's size and
  keys. It says what it saw in transcript notices the model never reads, beginning
  `marcketplace observer`, so a routine's transcript shows the module loaded. A failure in
  the observer is reported once per hook and never blocks a call. The guards that act on
  what it learns arrive in a later release (`docs/plans/guards-mod-build-plan.md`).
- `MARCKETPLACE_GUARDS` environment variable: `off` stops all observation except the load
  notice; `on` is the default. `warn` and `strict` are accepted and do nothing different
  until 1.4.0.
- Tests for the module (`claude plugin test plugins/marcketplace`, offline) and a local
  type-check config (`tsconfig.mods.json`). `ci/validate.yml` installs Claude Code 2.1.296
  and runs `claude plugin validate --strict .` and the tests.

### Changed
- `scrub_check.py` skips the TypeScript declarations Claude Code writes into
  `.claude-plugin/types/` when it loads the plugin from a folder; the folder is gitignored.

## [1.4.0] - 2026-10-09

A week of voice corrections and working sessions was mostly never captured: 39 ledger pairs
sat unpromoted, the monthly voice review failed and then waited a month, and about six
substantive sessions never reached the session queue. This release closes each route.

### Changed
- kb-dream promotes from `Voice/edits-ledger.md` on every non-quiet dream, unattended and
  from the knowledge base alone: a pattern recurring in 2+ ledger entries goes into its
  register note (or the avoid-list) automatically, citing the entries; a singleton becomes a
  `dream:` line, applied on tick. The chat and mail re-sample stays attended-only, falls due
  when `last_voice_review_at` is 30 days old and retries on every dream until done, instead
  of only on the first full dream of a month. See
  `skills/kb-dream/references/voice-review.md`.
- The voice register set is open-ended: the four in `voice.registers` are a floor, further
  register notes are discovered from `kb.paths.voice`, and kb-dream proposes a new register
  when 3+ ledger entries fit none. `shared/voice.md` now defines the edits ledger's writers
  and entry shape (compatible with existing entries, plus a `Said:` form and kb-dream's
  `Promoted:`/`Proposed:` markers).
- Session notes gain a `## Voice and tone feedback` section (verbatim corrections to how the
  user's writing reads), which kb-dream's extraction routes to the edits ledger, never to
  memory.

### Added
- The `SessionStart` hook sweeps recent Claude Code transcripts for substantive sessions the
  `SessionEnd` archive missed and queues them in `pending/` (conservative threshold, 2-hour
  idle rule, capped and cursored, `SESSION_LOG_SWEEP=0` to disable,
  `pending_sessions.py --dry-run` to preview). See
  `skills/session-log/references/pending-sessions.md`.

### Fixed
- action-sweep: a ticket's Open questions holds only other people's unaddressed mentions on
  the source issue and is omitted when there is none. The drafter's own doubts stay in the
  draft's own Open questions and are settled before the push tick (a ticket was filed with
  them).
- Timestamps: `generated.at`, the log date heading, `runs.<skill>.last_run_at` and cursors
  use the current time in `org.timezone` with its offset, not a UTC date or a placeholder
  midnight (kb-note, and the action-sweep, briefing and router state writes). See
  `shared/kb-conventions.md` and `shared/state-schema.md`.
- Size guard: measure the document just read instead of carrying "over the guard" forward
  from an earlier run's note. Skills kept skipping their `items` and `outcomes` writes after
  state had fallen well under 45 KB.

## [1.3.2] - 2026-10-09

### Fixed
- action-sweep missed tracker tags addressed to the user. Comments were fetched as markdown,
  which replaces a mention's account id with a placeholder, and a search-tier "is this really
  a question" filter then dropped real tags as "in passing". Comments are now fetched in the
  tracker's structured format and a tag matches on account id or the literal `@<user.name>`;
  every tag the user hasn't since addressed is a find, bar an explicitly bare "cc"/"fyi", and
  routes to `to-do` because it needs the user's own judgement. The tag scan covers issues the
  user is assignee or reporter on and still watches; an unwatch is a deliberate opt-out. See
  `skills/action-sweep/references/mention-search-method.md`.

## [1.3.1] - 2026-10-09

### Fixed
- The 45 KB size guard deadlocked the 1.3.0 shard migration on any install whose state was
  already over 45 KB: adding the `shards` pointer grows the main document, the guard refused
  that write, and every skill then stopped writing state, so cursors froze and runs repeated
  the same window. The guard now always allows a write that leaves a document smaller than
  it was and under 45 KB (re-read and compared afterwards). When the main document is over
  the guard, briefing's 1.3.0 migration shards every skill in one run and writes pointer and
  cleanup together, and a skill that cannot record `partial` anywhere says so in its run
  output instead of stalling silently.

## [1.3.0] - 2026-10-07

### Added
- State shards (draft). Full-body-replace connectors made every run resend the whole state
  document, which passed 49 KB and became unsafe for a model to re-type. Every skill's
  `runs.<skill>`, `cursors.<skill>` and skill-owned keys now live in a small sibling
  document named by `shards.<skill>` in the main state document, created by onboarding on
  the skill's first run after the migration, so a quiet run rewrites a few hundred bytes. A
  45 KB size guard makes a skill record `partial` instead of re-typing a document it cannot
  reproduce faithfully. `machines` is now written only when a tool prefix changed. See
  `shared/state-schema.md`.

## [1.2.0] - 2026-10-02

The idea pipeline is replaced by one interactive skill.

### Changed
- `idea-scout`, `idea-deep-dive` and `idea-wireframe` are replaced by `idea-spar`, a
  sparring partner for an idea you are actively working. Three lenses, each in its own
  reference file: **challenge** (the strongest case against), **reality** (what the code
  does today and what that makes cheap or expensive), **market** (what's out there, whether
  it matters to our positioning, whether it changes the outcome). Context you already have
  (the ticket, the kb, what you said) goes in as a known packet and is never restated.
  Every finding carries a source and a "so what".
- Wireframes are replaced by **sketches**: 2-3 alternative layouts at wireframe fidelity,
  built from a fixed mock component kit (`references/sketch-kit.html`), labels of three
  words or fewer, body copy as grey bars, one trade-off line per option. ASCII inline in a
  session, HTML in a pack.
- Output lands inline in the session; "pack it" publishes a shareable page (new tool
  category `page: publish`, falling back to a kb file).
- The only proactive run is the **Next watch**: an idea that moves into a
  `ideas.next_roadmap_values` slot gets a full pack, its forks go on the board as
  `<key>/d…` decision groups, and the briefing reports the pack link. `idea-decision` ticks
  dispatch `idea-spar` `decide`, which writes the idea's decision log.

### Added
- Profile keys `ideas.next_roadmap_values`, `tools.page`, `budgets.idea-spar`; state keys
  `cursors.idea-spar`, `ideas.<key>.pack_ref`, `ideas.<key>.pack_pending`.
- State and board migration 1.1.0 to 1.2.0: briefing closes old `<key>/q…`, `<key>/w-…`
  and `<key>/r` lines as `retired`; open `<key>/d…` groups stay and dispatch to idea-spar.
- `briefing` cross-checks two tracker-feed chat channels (work started, fix version
  changed) against the live tracker in one batched call and posts one `feed:` line in For
  you per contradicted claim. A tick runs `inline:investigate` (new category
  `feed-mismatch`). New profile keys: `chat.tracker_feed_channels.{work_started,
  fix_version}` and `budgets.briefing.feed_issue_keys`.

### Fixed
- `kb-dream` rotates `log.md` on its next run once it passes the writers' size cap, and an
  oversized log no longer counts as a quiet run, so a writer skill stops deferring its log
  line for weeks.
- `kb-dream` escalates a follow-up still open after three dreams to a `dream:` line.
- `proactive-router` retries its own blocked `pr:` lines once the profile key a block names
  is filled in.
- `skill-health-check` no longer counts every `voice_edits` entry as an edit: an entry
  records a draft, and only `edited: true` (set by the later comparison in `reply-draft` or
  `kb-dream`) counts. Stops `kb-note` drifting toward red on drafts kept as written.
- `skill-health-check`'s scoring rubric agrees with the skill: only a red score gets a board
  line.
- `reply-draft`'s worked example writes the draft to `Drafts/`, not `Inbox/`, so the model
  stops copying a path `kb-dream`'s draft reaping never looks in.
- `idea-ticket` no longer calls `voice.calibration_refs` undefined; the profile schema
  defines it.
- `state.items.<tag>` stores the line's verbatim `text` instead of a `text_hash` no script
  computed; the hub compares text directly (matches the router eval fixtures).
- `proactive-router` lists `machines` in the state it writes, and drops porting-era
  wording from its intro.

### Removed
- Categories `wireframe-reaction` and `idea-refresh`, the `inline:requeue` action, the
  `react` mode and taste log, the `investigated`/`wireframed` tracker labels (no skill
  writes a tracker label now), profile keys `ideas.labels`, `ideas.parked_roadmap_values`,
  `kb.paths.prototypes` and the three old `budgets` subtrees, and state keys
  `ideas.<key>.requeue_scout` and `.requeue_wireframe`.

## [1.1.0] - 2026-09-25

The canvas redesign: every tick means "yes, do it".

### Changed
- The board has five sections (Today, To-do, For you, Ideas, Closed) and a three-line
  header. The acknowledge/delegate split is gone; one tick table applies everywhere, with
  To-do as the only exception. Ownership is by tag prefix, not by section.
- Choices are option groups: a question line with one checkbox per option. Ticking two
  gets a `blocked · pick one` sub-line.
- One flow: the Router acts on every tick (dispatch, inline action, or option
  resolution); the Briefing only closes lines and reports.
- FYIs never go on the board. They are one line each in the briefing message.
- The Briefing is the only skill that posts. Every other skill records to `state.runs`
  and the message's new Runs block reports it, including fast-fails, amber and green
  health scores, and skills overdue against `briefing.expected_runs`. Per-skill webhooks
  and the proof-of-life post are gone.
- Fast-fails go to `state.runs`; the Plugin notices section is gone.
- `idea-scout` writes decision groups into idea blocks, records your ticked decisions in
  the research note (`decide` mode), watches the roadmap for a parked idea coming back,
  and refreshes requeued ideas first. `idea-deep-dive` writes its forks as option groups.
- `idea-wireframe` records your reaction to the taste log (`react` mode) and reworks on
  request; the critic ranks against real reactions. Requeues use state, not labels.
- `action-sweep` sweeps three new chat sources (your commitments, threads waiting on you,
  unanswered mentions), posts one line per find, and writes no dated note; a first tick
  drafts into `kb.paths.drafts/<tag>.md`, and `push` re-reads that draft. An unclear tier
  is a question with one option per tier. `reply-draft` accepts `chat-reply`.
- `skill-health-check` puts only a red score on the board; amber and green go to state. It
  owns the "output keeps getting edited" signal. `skill-eval` is manual only: run with no
  target, it lists queued red lines as candidates, and its outcome closes the line.
  `kb-dream` no longer self-settles its lines or raises `skill_eval` proposals.
- New shared contract `token-discipline.md`: quiet exits, fast-fail early, one job per
  run, subagents for bulk reading, lazy references, read once and write once, and never
  trading away a quality step. Every scheduled skill documents its quiet-exit condition.
- `plugin.json` now carries the same version as this changelog.

### Added
- `handler-contract.md` categories `chat-reply`, `to-do`, `term`, `idea-decision`,
  `wireframe-reaction`, `idea-refresh`, `skill-eval`; inline actions `inline:promote`,
  `inline:requeue`, `inline:to-do`; the `manual:skill-eval` queued sub-line.
- `state-schema.md`: `ideas.<key>` requeue flags, `runs.<skill>.ref`,
  `cursors.action-sweep.chat_since`, `cursors.idea-scout`, and the 1.0.0 to 1.1.0
  migration row. `profile-schema.md`: `ideas.parked_roadmap_values`,
  `briefing.expected_runs`, `budgets.action-sweep.thread_reads`.
- `briefing/references/migration.md`: the one-time board migration on the first run
  under 1.1.0.
- Six `proactive-router` eval cases: option pick, two picks, a line added under an idea
  block, an option edited then ticked, an `shc:` tick, a quiet run.
- `docs/skill-flow.md` redrawn for the new tick flow, and `docs/plans/` holding the
  redesign plan this release implements.

### Removed
- The `fyi` board line, the `skill_eval` proposal kind, `skill-eval`'s unattended
  proposal-driven mode and its handler mode, `action-sweep`'s dated Inbox note
  (`check_sweep_note.py` became `check_sweep_draft.py`), and every per-skill webhook.

## [1.0.0] - 2026-09-22

Thirteen skills, complete and validated against a fictional organisation.

### Added
- Daily loop: `briefing` (also the reporter) and `proactive-router` (the hub).
- Handlers: `reply-draft`, `kb-note`, `action-sweep`, `idea-ticket`.
- Idea pipeline: `idea-scout`, `idea-deep-dive`, `idea-wireframe`.
- Knowledge layer: `session-log` with plugin hooks, `kb-dream`.
- Meta: `skill-eval`, `skill-health-check`.
- Ten shared contracts, 54 reference files, 11 scripts.
- `check_refs.py`, which found eleven broken cross-references on its first run.

### Notes
- No organisation-specific literal appears anywhere under `plugins/`, enforced on
  every change.
- Every skill's always-loaded file is under 150 lines; the detail sits in references
  loaded on demand.
- Nothing irreversible happens without a tick, and a tick on one item is never
  authorisation for another.

## [0.1.0] - 2026-09-22

Foundation wave. Repository skeleton for the `marcketplace` Claude Code plugin marketplace:
marketplace and plugin manifests, the QA scripts that every later wave depends on
(`scrub_check.py` for organisation-literal detection, `line_budget.py` for the 150-line
`SKILL.md` cap), the porting procedure for subagents (`PORTING.md`), the GitHub Actions
validation workflow, and the stub README and `.gitignore`. No skills are ported yet.

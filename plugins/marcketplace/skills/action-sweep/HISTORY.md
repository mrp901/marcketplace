# action-sweep - design rationale (for editors; not loaded at runtime)

## 2026-12-11 the tracker app DM as a finder for tags (1.17.0)

No tool the routine has searches comments across issues: the connector reads one issue's
comments, a search asking for the comment field returns only the newest few, and full-text
comment search is banned (`mention-search-method.md`). Tags on issues outside the
assignee/reporter/watcher scan were invisible. The tracker's chat app DMs the user a notice for
every mention, so the DM is the cross-issue record.

- **Read the channel, not search.** Search hides bot posts unless bots are included, and the
  app's text comes back empty even then; only a channel read returns the body.
- **The subagent returns rows and judges nothing.** It drops only notices that are not mention
  notices (watching, reported, transitions), a shape test; every mention is surfaced.
- **Each row is a tag, then the existing steps apply.** Rejected: treating the notice as enough
  on its own; the comment is read to see whether the user has since addressed it.
- **Windowed forward progress.** The channel read is newest-first inside its range. Reading
  newest-first and advancing only on a full read stalls on a backlog (every run re-reads the same
  newest pages, never the old ones). So the DM is read in 7-day windows from `jira_dm_since`,
  oldest first; the cursor moves to the end of each complete window, and a window the page cap
  stops is discarded and recorded `partial`. Rejected: advancing to the oldest message read (it
  jumps over the unread range).
- **Scope.** A mention notice is an explicit tag, so the scan's scope does not apply to it.

## 2026-12-11 skill-eval (red health): cursors that move, comments read per issue (1.16.0)

Three red checks (29 Nov, 6 and 11 Dec): `chat_since` stuck at 28 Oct for 44 days, the Jira
mention scan dark or held at 16 Nov, and holes found only by reading the run note.

- **Oldest-first chat searches.** Newest-first searches under a cap read the newest end and
  never reached the old one, so the 1.10.3 hold kept the cursor where it was and every run
  re-read the same pages. Each search now runs oldest-first from `chat_since` (Slack
  `sort: timestamp`, `sort_dir: asc`), so a capped run has read everything up to its newest hit
  and the cursor advances to the least-advanced search. Rejected: advancing to the oldest hit
  read (it jumps the unread range, the silent loss the hold prevents). A connector that cannot
  sort ascending keeps the old hold.
- **Per-issue comment reads.** A JQL search with the comment field returns only the newest
  few comments, truncated, with no account id. The scan now pages issues oldest-first
  (`budgets.action-sweep.mention_issues`, default 25) and reads each issue's comments on their
  own (`listJiraIssueComments`, html), so `scanned_through` advances with the issues read.
- **Partial on a coverage hole.** A cursor that stopped short of the run start, or a source
  that could not be reached, records `status: partial` (`shared/token-discipline.md` rule 7).
- **Ticket updated-time.** A line saying a ticket lacks something names the `updated` time it
  was read at, and `targeted` re-checks the ticket before drafting (the 8 Dec line about a
  field already filled in by 11 Dec could not be dated).

## 2026-11-04 plain to-dos leave the board (1.12.0)

A tick on a to-do line dispatched `inline:to-do`, which only copied the line into the
owner's To-do section: no action behind it, and the owner works from `action-list` and attended
sessions, not the board. The For you section had grown to about 200 lines, many of them these.
A line now goes on the board only if its tick causes something (`surface-protocol.md`, "What
goes on the board"), so `to-do` finds are kept as `state.items` entries with `on_board: false`
and no board line. They are still deduped against, still carry their evidence ("you said so in
#planning"), and `action-list` reads them for its "I owe" section; the briefing message names
new ones in one line. The other finds keep their lines and end with their category's tick effect
(`tick → drafts a reply (nothing sent)`, `tick → drafts the ticket (2nd tick files it in Jira)`).

- Off-board entries are pruned 30 days after they left the board (`off_board_at`, set with
  `on_board: false`), not after `written_at`: a to-do found three weeks ago and moved off the
  board by the migration would otherwise vanish a week later, unseen. `action-list` verifies the
  source before ranking anyway. They are also pruned once `action-list` records the tag in its
  `settled` list (it found the to-do done), and the migration's Closed line names every tag it
  moved.
- On its first run under 1.12.0 it backfills the tick effect on its own old board lines (untouched,
  unticked, no sub-line), once (`cursors.action-sweep.tick_effects_backfilled`).
- `briefing`'s 1.12.0 migration takes existing untouched `sweep:` to-do lines off the board; it
  cannot write this skill's shard, so it records them in `off_board` in its own shard and this
  skill sets `on_board: false` on its entries on its next write.
- The `inline:to-do` action stays in the hub for a line the user adds; only this skill's use of
  it is gone.

## 2026-11-03 chat searches page; notetaker none; seed the shard (1.10.3)

The health check found the three chat sources read page 1 of each search and nothing more, so
a busy day lost hits past the first page with the cursor advanced over them. They now read
until a hit predates `chat_since` or `budgets.action-sweep.chat_pages` (default 3) pages, and
when the cap leaves hits unread `chat_since` stays where it was and the note says "chat capped
at N pages", so the next run retries instead of losing them. The notetaker source is skipped
silently when `notetaker.service` is `none` (the user has none and pulls Teams transcripts by
hand). The shard write now names the seeding step: this skill got its shard at 1.3.0, before
seeding existed, and never copied its own `sweep:` items across, so briefing's 1.6.0
migration deferred every run.

- The full-text tracker mention search (`comment ~ "<name>"` JQL) was tested directly
  against the reference instance and does not reliably return results. The
  assignee/watcher/reporter-plus-comment-scan method that replaces it is load-bearing;
  see `references/mention-search-method.md`.
- The two hard stops - never guess a routing tier, never push without this run's
  explicit go-ahead - were built in deliberately and are guardrails, not defaults to
  relax with more usage.
- "Chase, don't just list" (one targeted search per to-do before giving up on it) exists
  because a bare unresolved to-do is a worse output than a resolved one, but an unbounded
  chase risks burning the whole run's budget on one ambiguous item.

## 2026-09-22 port to marcketplace

Renamed from `canvass` to `action-sweep`. Ported per `PORTING.md`, generalising the
confirmation model into the surface's two-tick flow and adding the notetaker source, per
the task brief.

**Behaviours carried over, unchanged in substance:**
- The whole gather -> draft -> stop -> push-on-go-ahead shape.
- The cold-start 7-day lookback, stated plainly in the note.
- The canvas-count guardrail (stop and ask above `budgets.action-sweep.canvas_guard`).
- "Chase, don't just list" with its one-search-per-item cap.
- The additive-comment rule - never overwrite an existing ticket's description or AC.
- The one-note-per-day overwrite-not-duplicate rule.
- The assignee/watcher/reporter mention-search method and the explicit statement that the
  obvious full-text search doesn't work.
- The three-tier sizing rule (small / larger / larger+defined) and the refusal to guess.

**Behaviours added (per the task brief):**
- A fourth gather source: notetaker meeting action items within `notetaker.lookback_days`,
  subject to the same drafting/confirmation discipline as the other three.
- Handler status: three modes (`targeted`, `meeting`, `push`) per `handler-contract.md`.
- The two-tick confirmation flow replacing the source's single "the user says push it in
  chat" gate: sweep mode posts one delegate line per routable candidate; a first tick
  dispatches `targeted`/`meeting` (drafts/re-confirms, returns `needs_confirmation`); the
  hub's resulting `sweep-push` line's tick is the only thing that dispatches `push`,
  which is the only mode that writes to the tracker.

**Decisions made where the source skill and the shared references were silent:**
- **Cursor moved from the note's own frontmatter into `state.cursors.action-sweep.
  scanned_through`.** The source skill's own ground rule said "state lives in the vault
  note itself, not a separate tracking file - one place for the cursor, not two copies to
  drift." `state-schema.md` already lists `cursors.action-sweep: {scanned_through}` as a
  shared-schema key, so the marketplace's own state document is now that one place
  instead of the note. This is a real behaviour change, not a relocation - flagging it
  explicitly since the source's own stated reasoning ("one place, not two") was used to
  justify the opposite choice originally. If the orchestrator wants the note to stay
  authoritative instead, `state.cursors.action-sweep` would need to be dropped from the
  schema, since keeping both is exactly the two-copies-drift problem the source warned
  about.
- **Where the "larger" tier's tracker write actually happens.** `handler-contract.md`'s
  category table separately lists `ticket-idea -> idea-ticket draft` (two-tick to
  `file`), which is the ideas-board specialist. The source skill pushed all three tiers
  itself. I kept action-sweep's own `push` mode responsible for all three tiers
  (unchanged from source) rather than routing "larger" candidates out to `idea-ticket`,
  because PORTING.md instructs against inventing new cross-skill delegation the shared
  references don't state outright, and `handler-contract.md` never says action-sweep's
  own "larger" tier candidates should be re-tagged `ticket-idea` instead of
  `ticket-reply`/`ticket-minor`. **Open question for the orchestrator:** should a
  "larger"-tier candidate from a sweep get a `ticket-idea` delegate line (dispatching to
  `idea-ticket`) instead of staying inside action-sweep's own push? That would remove
  ideas-board logic (and the `idea-ticket` audit step's stronger critic model, per
  `model-tiers.md`) from this skill entirely, which may be the intended design - as
  written, this port preserves the source's single-skill-does-all-tiers behaviour instead
  of guessing at that split.
- **No explicit meeting-count cap for the notetaker source.** `profiles/example.md`'s
  `budgets.action-sweep` block has no notetaker key; I bounded the fourth source by
  `notetaker.lookback_days` alone (time window, not a count). See
  `profiles/extract/action-sweep.local.md`'s notes. Flagging in case
  `budgets.action-sweep.notetaker_meetings` (or similar) should be added to
  `profile-schema.md` once real usage shows a 7-day window can return enough meetings to
  matter.
- **Unclear-routing candidates get no delegate line at all**, rather than a delegate line
  that asks the classification question on the surface. A surface tick can only mean
  "dispatch" or "close" per `surface-protocol.md`'s two section types - there is no tick
  shape for "here is my answer to your classification question." Keeping the item
  unrouted in the note (with a stated callout) and out of the surface entirely was the
  only structural way to keep "never guess" true under an unattended run. Open question:
  should the note's "Unclear routing" section itself feed some other mechanism (a
  Plugin notices fast-fail-style line) so it isn't only discoverable by opening the note?

**Nothing was dropped.** Every fixed fact in the source's "Fixed facts" section moved to
`profile.*` (see `profiles/extract/action-sweep.local.md`); the sizing
rule, both ticket-draft shapes, the note structure, the gather procedure and the mention-
search method all moved to `references/` with pointer lines left in `SKILL.md`, per
`line_budget.py`'s relocation requirement.

**Open questions for the orchestrator**, beyond the two flagged above:
- No `evals/` directory exists under `source/canvass/` to carry forward or
  re-fictionalise - this port ships with none, same as the source. Flagging so this isn't
  mistaken for an omission during QA.
- `tracker.issue_types.bug` could not be extracted from this source (only `story` and
  `epic` ids are named as fixed facts) - noted in the extract file's "ambiguous or
  missing values" section rather than guessed.

## 2026-09-22 orchestrator sign-off on the two open questions

**The sizing tiers stay with this skill.** The port asked whether a "larger" candidate
should be handed to `idea-ticket` rather than filed here, since that skill specialises in
ideas-board tickets. Decision: keep all three tiers here, as the source had them. The
sizing call and the draft are made together from one gathered context; handing off would
mean re-deriving that context in another skill, and `idea-ticket`'s value is its audit loop
over a rough problem a human described, not over an already-drafted sweep candidate.

The known consequence, recorded so nobody is surprised by it: a larger-tier candidate filed
from a sweep does not pass through `idea-ticket`'s critic audit, where the same idea raised
directly through `idea-ticket` would. That is an accepted difference, not an oversight. If
it turns out to matter, the change is small: have the `targeted` mode return
`next_action.category: ticket-idea` for the larger tier instead of `sweep-push`, and the
tick dispatches the specialist, at the cost of one extra tick.

**The cursor stays in the shared state document.** The port noticed that the source's own
ground rule said state belongs in the note, one place not two, and that the shared schema
says otherwise. Both are right about different things. The source's rule was about to-dos
and flags, where two copies drift and cost twice. A cursor is not that: it is machine
bookkeeping every skill keeps in one shared place, and the note may be unreachable on a run
where the knowledge base connector is down, which is exactly when the cursor still needs to
be correct. The note continues to print `scanned_through` for a human reader; that printed
value is an echo, not the source of truth.

## 2026-09-24 `targeted`/`meeting` draft directly when dispatched with no anchor

`proactive-router`'s shared category table (`categories.md`/`handler-contract.md`) routes
`ticket-reply` and `ticket-minor` items to `action-sweep`'s `targeted` mode regardless of
where they were classified - including items the hub itself classified straight from a
Slack reaction or saved message, which never passed through this skill's own sweep and so
never got a note anchor. `targeted`'s contract only documented the anchor-read path,
leaving that case undefined; a real run hit it with five backlog items on the surface,
four of which had no anchor to read.

Considered four alternatives (full write-up and diagrams in the session that found this):
a new `targeted-adhoc` mode; the hub synthesising the anchor itself before dispatch; and a
new `ticket-direct` category with its own handler. Rejected the hub option outright - it
would have the hub writing into a kb note, which only handlers are supposed to do (see
`../../shared/handler-contract.md`'s inline-vs-dispatch boundary: the hub's only writable
store is the surface). Rejected the new-category option as the most correct in isolation
but the most new surface for two categories that don't need a whole second handler. Landed
on extending `targeted`/`meeting` in place: branch on whether `item.ref` already resolves
to a note anchor, and if not, draft into today's note directly (same sizing and
draft-format logic, same note this skill already owns and writes in sweep mode) before
continuing exactly as the anchor-found path. `push`'s existing re-read-the-note-fresh step
needed no change - it already re-reads whatever is on record when it fires, whether that
draft was written during a sweep or during this dispatch.

The "never re-runs the sweep" hard stop stays intact: drafting one item is not gathering
all four sources again, so this doesn't reopen the sweep, it just gives `targeted` a
second way to produce the same anchor a sweep would have.

## 2026-09-25 canvas redesign (1.1.0): every tick means yes, do it

**Three new chat sources** since `cursors.action-sweep.chat_since`: commitments the user
made (`from:me`), threads waiting on the user (`with:me is:thread`, someone else spoke
last), and unanswered mentions. Slack replies and mentions were the one source of actions
the plugin never swept. Thread bodies go to `search`-tier subagents, capped by
`budgets.action-sweep.thread_reads`. **One concrete action per find:** `chat-reply` to
`reply-draft`, `to-do` to the user's own list, the ticket tiers to this skill.
**The dated Inbox note is gone.** The For you line is the record of a find; a draft exists
only once the user ticks, written by `targeted`/`meeting` to `kb.paths.drafts/<tag>.md`
per the transient-drafts contract, and `push` re-reads that draft. This resolves the
2026-09-24 anchor problem outright: there is no anchor, only a draft path.
`references/note-structure.md` became `references/draft-format.md` and
`scripts/check_sweep_note.py` became `scripts/check_sweep_draft.py`. **Unclear routing**
is now a question with one option per tier, which answers the port's open question about
how an unrouted item ever gets seen: the user picks, the hub dispatches `targeted` with
the chosen tier. The "never guess a tier" and "never push outside `push`" hard stops are
unchanged; "never send anything" joined them.

## 2026-10-07 state shards

The state page passed 49 KB and a full-body-replace write became unsafe to re-type, so `cursors` and `runs` move to its own shard. See `shared/state-schema.md`, "Shards".

## 2026-10-09 tracker tags were being missed

Two real tags went unsurfaced (one on a ticket the user reports, one walking through ACs). Two causes. The comment scan read markdown, which replaces a mention node's account id with a placeholder (`data-id="id-0"`), so the account-id match never fired; and a search-tier subagent dropped a tag it judged "in passing, no ask". Now comments are read in the structured format, a tag matches on the account id or the literal `@<user.name>` (plain-text tags carry no id), and every unaddressed tag routes to `to-do` rather than a `ticket-reply` draft: the user's words were "this needs my personal judgement". Untagged comments stay out of scope, by the user's choice.

Same day, the user's answers on scope and edges: the tag scan covers issues the user is assignee or reporter on and still watches ("never JUST watched", and an unwatch is a deliberate opt-out); a comment that is nothing but a bare "cc"/"fyi" is dropped, anything more surfaces ("err on the side of caution"); and a tag is "always to-do", even when it implies a ticket.

## 2026-10-09 the drafter's own questions stay out of the ticket

A Task drafted from a ticked line with no source issue carried the drafter's own design guesses (which other reports, truncate where, fixed or relative width) in the Ticket block's Open questions, so the push filed them. The user deleted the subsection the same day and rewrote AC1 to hand the width choice to the developer. That subsection was only ever meant for other people's unaddressed mentions on the source issue. Now the rule says so outright: it is omitted when there is no source issue, and the drafter's own doubts go in the draft's own Open questions, to be settled or written into an AC before the push tick. The user also raised the priority and unassigned themself on the same ticket; one instance, so no default changes yet.

## 2026-10-13 shared lists to their writers' shards (1.6.0)

After the 1.3.0 shards, `items` and `outcomes` still sat in a 27 KB main state page, so
every run that posted a board line had to re-type all of it through a full-body-replace
connector. Runs judged that too risky and skipped it (several unattended runs),
freezing the ledger the hub reads ticks against. Its `sweep:` items now live in its own
shard, pruned of tags in briefing's `closed`; dedupe reads every shard's `items`. A sweep
run writes one small page. See `shared/state-schema.md`, "Shards".

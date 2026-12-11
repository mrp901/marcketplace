# Gather procedure

Run all eight sources independently; a failure in one never blocks the others. Record
that source as "couldn't reach X" in `runs.action-sweep.note` and move on, same fail-fast
principle as `briefing`. Every thread, transcript or canvas body is read by a
`budgets.models.search`-tier subagent that returns a short structured answer (what is
asked, who owes it, the permalink, and nothing else), capped at
`budgets.action-sweep.thread_reads` reads across the whole run; raw bodies never enter
this skill's own context (`../../../shared/token-discipline.md`).

**The extractor decides nothing.** It returns every candidate in the body, each with a
short quote and its permalink, and never drops one as irrelevant, in passing, already
handled or not a real ask. Every "keep only" and "skip" rule in the sections below is
applied by this skill on `budgets.models.worker` after the extractor returns
(`../../../shared/model-tiers.md`, "Extraction decides nothing").

## 1. Chat canvases (current state, no cursor)

Search for canvases authored by the user, most recent first. Read every one found; the
extractor returns every outstanding action or to-do on it, quoted. This skill then keeps
only items that plausibly need a tracker reply or ticket, skipping kb-admin, personal, or
process to-dos.
Canvases represent current state, not a stream; there is no "since" filter here.

**Guardrail.** If the search turns up more than `budgets.action-sweep.canvas_guard`
canvases, stop this source and ask which are current before reading all of them.
Unattended, this becomes a one-line note on this source only (not the whole run): "too
many canvases (`N` > guard) - run interactively to pick".

**Chase, don't just list.** If a to-do names a specific, searchable source already within
reach (a named DM, a named channel, a named thread), do one targeted search there before
posting the to-do as unresolved. Cap it at `budgets.action-sweep.targeted_search_per_todo`
(one) search per to-do.

## 2. Tracker comments mentioning the user (since `scanned_through`)

See `mention-search-method.md` for the full procedure and why the obvious full-text
search doesn't work. On cold start (no cursor recorded yet) default to
`budgets.action-sweep.cold_start_days` and say so in the run record; a safe, stated
default, not a silent one. Every tag the user hasn't since addressed routes to `to-do`
(bar a bare "cc"/"fyi"); the subagent summarises it, it never filters it out.

## 3. Tickets currently assigned to the user (current state, no cursor)

`tracker: search issues (JQL)` with `tracker.my_work_jql`. This is "what's currently on
my plate", not an incremental feed: always the full current list, every run. Only a
ticket with an open question addressed to the user, or a due date passed, produces a
line; the rest are the briefing's Tracker snapshot's job, not this skill's.

## 4. Notetaker action items

Skip this source silently when `notetaker.service` is `none`: no ToolSearch, no "couldn't
reach" note. A one-word "notetaker: none" in the run note is enough.

`notetaker: list meetings` within `notetaker.lookback_days`, then `notetaker: transcript`
per meeting (via the subagent) to pull action items the user committed to in that
meeting. Often the highest-signal source and the easiest to lose: a spoken commitment has
no other record once the meeting ends. Subject to the same drafting and confirmation
discipline as every other source.

## 5. Commitments the user made in chat (since `chat_since`)

`chat: search messages` with `from:me`, `after` set to `chat_since` as a Unix timestamp
(see "Paging the chat searches"; forms in `../../../shared/tool-capabilities.md`), paged per "Paging the chat searches" below. The
subagent reads each hit and returns every first-person statement about future action,
quoted with its permalink. This skill then keeps only promises with a concrete object:
"I'll send the figures Friday", "leave the rollback with me", "I'll raise a ticket for
that". An acknowledgement ("sounds good", "will do" with no object) is not a commitment. Each commitment routes to `to-do` unless
it is itself a ticket to raise (`ticket-minor`/`ticket-reply`) or a reply owed
(`chat-reply`).

## 6. Threads waiting on the user (since `chat_since`)

`chat: search messages` with `with:me is:thread`, `after` set to `chat_since`. The extractor returns
each thread's last speaker, last message and the user's last reply, quoted; this skill
then keeps only threads
where someone other than the user spoke last and the last message asks the user
something, or answers a question the user asked and now awaits their reply. Routes to
`chat-reply`. A thread the user already replied to after the ask is dropped.

## 7. Unanswered mentions (since `chat_since`)

`chat: search messages` for the user's own mention, `after` set to `chat_since`. The extractor
returns every mention with its text and any reply or reaction from the user; this skill
then keeps only mentions the user has neither replied to nor reacted to. A bare "cc" mention with no ask
is dropped, not listed. Routes to `chat-reply`, or `to-do` when the mention hands the user
a task rather than a question.

## 8. Jira app DM (since `jira_dm_since`)

The tracker's chat app DMs the user a notice for every mention, which is the one
cross-issue record of tags the tracker connector cannot search (`mention-search-method.md`
says how a find is then checked). Read it as a source of its own: it never replaces source 2,
and a failure here or there never blocks the other. Skip it with a one-word "jira DM: none"
in the run note when `chat` is unresolved.

1. **Channel.** `profile.chat.tracker_dm_channel_id` when present. Else
   `state.cursors.action-sweep.jira_dm_channel`. Else discover it once: `chat: search
   messages` with bots included (Slack: `include_bots: true`; bot posts are hidden
   otherwise) for messages from the tracker's app in direct messages, and write the id to
   `jira_dm_channel`. Never guess an id; no unambiguous hit means "couldn't reach jira DM:
   channel not found" in the note, and the source is skipped this run.
2. **Start.** `cursors.action-sweep.jira_dm_since`. Cold start (absent): the existing
   `scanned_through` date, no earlier than 60 days ago, and say so in the note.
3. **Windows, oldest first.** The channel read returns newest first inside whatever range
   it is given, so walk forward in time. A window is `[jira_dm_since, jira_dm_since + 7 days]`,
   with `latest` capped at now. Read it completely: `chat: read channel` (Slack:
   `slack_read_channel`, `oldest` and `latest` timestamps, `limit` 100, `response_format:
   concise`), paging within the window until it runs out. Use this verb, not search: a
   search returns the app's messages with empty text. Then take the next window while
   `budgets.action-sweep.chat_pages` pages (shared across all windows in the run) last. A
   window the page cap stops mid-way does not count; its pages are discarded.
4. **Rows.** A `budgets.models.search`-tier subagent reads each window's bodies (counted in
   `thread_reads`, one read per page) and returns only **mention notices** as rows: issue
   key, comment id (`focusedCommentId` in the link), author, timestamp, one-line snippet. A
   mention notice reads "<author> mentioned you in a comment on a <type>". It reports every
   one and judges nothing. Its other notices ("commented on a <type> you are watching / you
   reported", "transitioned ...") are not tags: it drops them, a shape test, not a relevance
   call. An edited comment produces a second notice with the same comment id: one row per
   comment id, across windows too. Windows are processed oldest first, so earlier windows'
   tags are handled before later ones, and every tag from a complete window is surfaced in
   this same run (capped by `mention_issues`, see `mention-search-method.md`).
5. **Cursor.** After each complete window, `jira_dm_since` moves to that window's `latest`,
   or to the newest message timestamp read when the window reached now. A run that cannot
   finish a window (page cap, an unreadable page, the `mention_issues` cap) keeps the cursor
   at the previous complete window's end and records `partial` with how far it got (the
   oldest and newest timestamps of the last window tried). Every run therefore advances by at
   least what it completed, and an old backlog drains in order. A single window over
   `chat_pages` pages can never complete: narrow that window to a day (still oldest first)
   and note it.
6. **Skip what is held.** A row whose comment id is already in a `to-do` or board line's
   `ref` (the link carries `focusedCommentId`) is dropped, so a re-read never duplicates.

The remaining rows go to `mention-search-method.md` "The DM as the finder".

## Paging the chat searches (sources 5, 6 and 7)

Each search runs oldest-first from `chat_since` (Slack: `sort: timestamp`, `sort_dir:
asc`) and takes the cursor in the tool's own `after` parameter as a Unix timestamp, which
is inclusive, never as `after:<date>` in the query text (a date is a whole day, so it
cannot say where inside a day reading stopped). Drop any hit whose timestamp equals the
cursor: it was already read. Every page read joins on to the cursor. Read pages until the search runs out or
`budgets.action-sweep.chat_pages` (default 3) pages have been read. A search that ran out
has covered up to this run's start; a capped one has covered up to the newest hit it
read, and the rest is the next run's. `cursors.action-sweep.chat_since` moves to the
newest hit timestamp read, taking the minimum across the three searches (the
least-advanced), so a busy day cannot hold the cursor and no day is skipped; write "chat
capped at N pages, read to <date>" in `runs.action-sweep.note`.
Never narrow the window to recent days to save pages: an unread range is still owed, and
only the cursor says where reading starts. A connector that cannot sort ascending reads
newest-first and, when capped, leaves `chat_since` where it was ("chat capped, cursor
held"). Either way a capped search makes the run `partial`.

## Dedupe across every source

One find can surface through several sources (a meeting commitment that is also a chat
promise, a mention inside a thread already waiting on the user). Dedupe by permalink or
ticket key against this run's other finds and against every tag in `state.items`, so a
find already on the board, or already kept off it as a to-do (`on_board: false`), whoever put
it there, is never posted twice. When two sources
describe one find, keep the one with the most concrete action.

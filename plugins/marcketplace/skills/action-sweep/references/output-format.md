# Output format and worked examples

## For you lines (end of the sweep flow)

One line per find that a tick can act on, in `../../../shared/surface-protocol.md`'s
grammar, tag `(sweep:<yymmdd>-N)`, category emoji from `handler-contract.md`, reading as
the action a tick causes and ending with that category's tick effect, copied from
`surface-protocol.md`'s table. Against `profiles/example.md`:

```
- [ ] (sweep:260922-1) 🎫 [minor] draft a Story under FLT-401: truncate long load names in the summary table · https://northwindlogistics.slack.com/docs/TEXAMPLE001/FEXAMPLECANVAS9 · tick → drafts the ticket (2nd tick files it in Jira)
- [ ] (sweep:260922-3) 💬 draft a reply to Owen in #freight-ops: he's waiting on your call about the support-ticket spike · https://northwindlogistics.slack.com/archives/CEXAMPLEFRTOPS1/p1758600001000100 · tick → drafts a reply (nothing sent)
- [ ] (sweep:260922-5) 🗓️ draft the follow-up you took in Tuesday's dock sync: confirm multi-yard scope with Ana · notetaker:meeting/2026-09-20-dock-sync · tick → drafts the follow-up (2nd tick writes it to Jira)
```

**A `to-do` is not a board line.** Ticking it would dispatch nothing, so it is a decision for
nobody: it keeps a tag and a `state.items` entry with `on_board: false`, the `text` written
as it would have read, and `action-list` picks it up. Two of the finds above (260922-2 and
-4) were to-dos:

```
sweep:260922-2  on_board: false  to-do: answer Tomasz on FLT-514 - should the same-weekday comparison include cancelled loads? (he tagged you) · https://northwindlogistics.atlassian.net/browse/FLT-514?focusedCommentId=10231#comment-10231
sweep:260922-4  on_board: false  to-do: send Tomasz the Q4 capacity figures by Friday (you said so in #planning) · https://northwindlogistics.slack.com/archives/CEXAMPLEPLAN001/p1758600002000200
```

Keep the evidence in the text (who tagged, what was promised and to whom, where): it is what
`action-list`'s "I owe" section reads. The briefing message names the new ones in one line.

A tracker tag is a to-do, even when it reads as a status update; its ref is the comment permalink (`focusedCommentId`), never a bare issue link. Tomasz tags the user
while walking FLT-212's ACs ("AC2: rows are clickable BUT only one carrier opens when
there are several..."), with no question mark:

```
bad:  (nothing kept - "mentions the user only in passing, no ask")
bad:  - [ ] (sweep:260922-7) 🎫 draft a reply on FLT-212: Tomasz walked through the ACs
good: sweep:260922-7  on_board: false  to-do: Tomasz tagged you on FLT-212's ACs - AC2's clickable rows only open one carrier when there are several · https://northwindlogistics.atlassian.net/browse/FLT-212?focusedCommentId=10377#comment-10377
```

Only a comment that is nothing but a bare cc or fyi is dropped:

```
dropped:  "@<user.name> cc"
surfaces: "fyi @<user.name>, done" · "cc @<user.name> for visibility on the AC2 call"
```

A candidate whose tier is unclear is a question, not a guess:

```
- Which tier for "rework the load-plan export"? (from #freight-ops, 21 Sep)
  - [ ] (sweep:260922-6a) 🎫 [minor] small: a Story under FLT-401 · tick → drafts the ticket (2nd tick files it in Jira)
  - [ ] (sweep:260922-6b) 🎫 larger: an idea on FIG for discovery first · tick → drafts the ticket or comment (2nd tick writes it to Jira)
  - [ ] (sweep:260922-6c) 🎫 larger, defined: a new epic in FLT · tick → drafts the ticket or comment (2nd tick writes it to Jira)
```

The run record (`runs.action-sweep.note`) is one line: `7 finds: 2 chat, 1 mention, 1
tracker, 1 meeting, 1 canvas, 1 tier question`.

## Worked example: `targeted` handler dispatch

Payload: `item.tag: sweep:260922-1`, `item.category: ticket-minor`, `mode: targeted`.
Reads the canvas to-do through a subagent, sizes it small, writes
`Drafts/sweep-260922-1.md` per `draft-format.md`, and returns:

```json
{
  "status": "needs_confirmation",
  "report_line": "drafted a Story under FLT-401: truncate long load names in the summary table · Drafts/sweep-260922-1.md",
  "artefacts": [{"kind": "sweep_draft", "ref": "Drafts/sweep-260922-1.md"}],
  "next_action": {"category": "sweep-push", "text": "push: file Story 'truncate long load names' under FLT-401 from the draft", "ref": "Drafts/sweep-260922-1.md"}
}
```

The hub writes the fresh `sweep-push` line under the sub-line; only its tick dispatches
`push`.

## Worked example: `push` handler dispatch (the confirming tick)

Payload: `item.category: sweep-push`, `mode: push`, `item.ref: Drafts/sweep-260922-1.md`.
Re-reads the draft fresh (picking up any edit the user made), files the Story against
`tracker.default_parent_epic`, and returns:

```json
{
  "status": "done",
  "report_line": "filed FLT-407: truncate long load names in the summary table · https://northwindlogistics.atlassian.net/browse/FLT-407",
  "artefacts": [{"kind": "tracker_issue", "ref": "FLT-407"}],
  "next_action": null
}
```

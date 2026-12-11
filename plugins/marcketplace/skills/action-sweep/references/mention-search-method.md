# The tracker-mention search method

**Hard-won knowledge - do not rediscover this the slow way.** A full-text tracker search
for "comment mentions me" (`comment ~ "<user name>"` or equivalent JQL) does **not**
reliably return results. This was confirmed by direct testing against the reference
instance, not assumed. Never fall back to it, even as a "quick check" - it silently
misses real mentions, which is worse than finding nothing, because it looks like it
worked.

Use this method instead, every run:

1. `tracker: search issues (JQL)` for issues the user is assignee or reporter on **and**
   still watches: `(assignee = currentUser() OR reporter = currentUser()) AND watcher =
   currentUser() AND updated >= <cursor> ORDER BY updated ASC` (or the cold-start window
   - see `gather-procedure.md`), fields `summary, status, updated` only, paged until the
   results run out or `budgets.action-sweep.mention_issues` issues have been read. Oldest
   first, so `scanned_through` advances to the `updated` of the last issue whose comments
   were fully read and a capped run still makes progress; a capped run is `partial` and
   its note says how far it reached.
2. For each issue returned, read its comments on their own, in the tracker's structured
   format, never markdown, newest first, paging until a comment predates the cursor
   (Jira connector: `listJiraIssueComments`, `responseContentFormat: html`; ADF where
   the connector offers it). Never use the comments a JQL search embeds: on the
   reference instance they are cut to the newest five, bodies truncated, mention ids
   stripped (one issue on 11 Dec: 5 of 21), and since 24 Nov the comment scan built on
   them has reported "comment field not enabled on this Jira site". Scan for a tag: the
   user's name in a mention, matched two ways, either hit counts. (a) A mention node
   whose account id is `user.tracker_account_id` (ADF `attrs.id`; the connector's HTML
   `data-user-id`). Markdown and JQL-embedded bodies strip that id - the node renders as
   `<custom data-type="mention" data-id="id-0">@<user.name></custom>`, a placeholder,
   not the account - which is why this step reads the structured format. (b) The literal
   string `@<user.name>` (or the `@` text of any node (a) matched, the tracker's own
   spelling) in the comment text, which catches a tag typed as plain text that never
   became a mention node and carries no id anywhere. A comment with neither is not a
   tag, even on the user's own ticket; don't widen to untagged comments. A tag is a find
   on its own: never drop one because it reads as "in passing" or has no question
   mark; whether it needs anything is the user's judgement, not the sweep's. The one
   exception: drop it when the comment's whole text, mentions and punctuation aside, is
   a bare "cc" or "fyi" (any case). Anything more ("fyi, done") surfaces; when in doubt,
   surface.
3. For each tag, check whether the user has since **specifically addressed that
   comment** - a reply that responds to its content, not just any later comment on
   the same issue. A chronologically later comment about a different point in the same
   thread does not count as addressing it. If it is genuinely unclear whether it has been
   addressed, treat it as unaddressed - that is the safer failure, since an unaddressed
   mention becomes a visible item rather than a silently dropped one.
4. Group matching comments by issue. One issue can carry a mix - some mentions
   addressed, some not. Carry that mix forward rather than collapsing the whole issue to
   one bucket: an addressed commitment on an issue can produce a draft ticket while a
   separate unaddressed tag on the *same* issue still gets its own `to-do` item. A tag
   is always `to-do`, even when it implies a ticket (its text can say so); the "more
   concrete action" rule in `sizing-and-routing.md` never pulls a tag elsewhere.

**Deliberate scope, not an accident:** only tags on issues the user is assignee or
reporter on and still watches surface. Watched-only issues are out, and so is an
assigned or reported issue the user has unwatched - an unwatch is a deliberate opt-out.
A tag outside that scope never surfaces (issue scan only; DM finds: see below); don't quietly widen the search to catch it.

## The DM as the finder (gather source 8)

No tool the routine has searches comments across issues, so the scan above only sees the
assigned/reported/watched issues it can list. The tracker app's DM to the user closes the
gap: it carries one notice per mention, on any issue. Each mention row kept by
`gather-procedure.md` source 8 (a `mention-comment` or `mention-description` notice) is a tag
by itself, because the tracker only sends that notice for a mention of the user. No
full-text search is involved, so the warning at the top does not apply.

For a `mention-comment` row, apply steps 2 to 4 above: read that issue's comments
(`listJiraIssueComments`, html), find the tagged comment by id, decide whether the user has
since specifically addressed it, and group by issue. An unaddressed tag is a `to-do`. A
comment whose whole text is a bare "cc" or "fyi" is dropped as in step 2; the snippet is not
enough to decide it, so read the comment. If the id is not found (a deleted comment, a page
that did not reach it), say so in the note and keep the row as a to-do rather than drop it.

For a `mention-description` row there is no comment to find. Step 3 adapts: the tag is
addressed when the user replied in a comment on that issue after the notice timestamp (read
the issue's comments, and its description or changelog if the reply is unclear); otherwise
it is unaddressed and a `to-do`. When in doubt, treat it as unaddressed.

**Reads and budget.** One comment read per issue, however many rows it has. At least half of
`budgets.action-sweep.mention_issues` (rounded up) is reserved for DM rows; the issue scan
gets the rest. DM rows beyond the reserve wait for the next run and make this one `partial`;
the DM cursor then stays at the end of the last window whose rows were all read
(`gather-procedure.md`, source 8).

**Ref.** A DM-found tag's `to-do` or board line carries as its `ref` the comment permalink
with `focusedCommentId` (a description mention: the notice's chat permalink), never a bare
issue link, so the next run's skip has something to match.

**Scope.** The "deliberate scope" paragraph above governs the issue scan only. A mention
notice is an explicit tag on any issue, so assignee, reporter and watcher scope does not
apply to a DM find, and surfacing one is not quiet widening. The plain notices ("commented on
a ... you are watching / you reported") are not tags and are ignored.

**Dedupe.** Tags, from the DM and from the issue scan alike, dedupe by comment id only,
never by ticket key: a DM find and an issue-scan find for the same comment id are one find
(keep one), and two tags on one issue stay two finds.

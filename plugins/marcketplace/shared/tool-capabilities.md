# Tool capabilities

The indirection layer that lets a `SKILL.md` name what it needs done, not which concrete tool does it. A skill's `## Needs` lists categories and verbs from this table; the runtime resolves each to an actual tool prefix at run start. This keeps every skill portable across services - Slack or Teams, Jira or Linear, Confluence or SharePoint - without a single edit to the skill itself.

## Category verbs

The starting set below is not exhaustive on its own; it is extended with every verb the skills actually call for, drawn from the source skills' real tool calls.

| Verb | What it does | Typical tool names (hints only) | Used by |
|---|---|---|---|
| `chat: read canvas` | Read the surface's current content and section addressing | `slack_read_canvas` | briefing, proactive-router, idea-spar, kb-dream, action-sweep, skill-health-check, action-list |
| `chat: update canvas` | Write one batch of operations against a surface addressing snapshot | `slack_update_canvas` | briefing, proactive-router, idea-spar, kb-dream, action-sweep, skill-health-check |
| `chat: search messages` | Search DMs and channel history; see the search forms below | `slack_search_public_and_private` | briefing, action-sweep, action-list, idea-spar (prior-statement sweep) |
| `chat: read channel` | Read one channel's or DM's history, newest first, bounded by `oldest` and `latest` timestamps, up to 100 messages a page | `slack_read_channel` | action-sweep (Jira app DM) |
| `chat: read thread` | Fetch one specific thread or message by its permalink, when a reference already names it | `slack_read_thread`, `slack_get_permalink` | reply-draft, session-log (capture), action-sweep, action-list |
| `chat: search users` | Resolve a name to a user id when not already known | `slack_search_users` | briefing |
| `chat: send message` | Post directly to a channel - the `chat_message` notify fallback | `slack_send_message` | briefing, kb-dream, notify fallback (any skill) |
| `tracker: search issues (JQL)` | Query the issue tracker for a candidate set | `searchJiraIssuesUsingJql` | briefing, action-sweep, action-list, jira-story, idea-spar (prior-statement sweep) |
| `tracker: get issue` | Fetch one issue's full fields and links; the connector returns only a comment count, not the comments | `getJiraIssue` | action-sweep, action-list, jira-story |
| `tracker: read comments` | Read one issue's comments, paged; `responseContentFormat` is `markdown` or `html` (not `adf`); `html` carries each mention's account id (`data-user-id`) and `parentId` on replies | `listJiraIssueComments` | action-sweep |
| `tracker: create issue` | File a new issue | `createJiraIssue` | action-sweep (push), action-list, jira-story (new mode) |
| `tracker: edit issue` | Update fields on an existing issue; a description edit replaces the whole text | `editJiraIssue` | jira-story |
| `tracker: link issues` | Create a real link between two issues | `createIssueLink` | jira-story |
| `tracker: add comment` | Post a non-destructive comment to an existing issue | `addCommentToJiraIssue` | action-sweep (push), action-list |
| `ideas: search issues (JQL)` | Query the ideas board for a candidate | `searchJiraIssuesUsingJql` (ideas project) | idea-spar |
| `ideas: get issue` | Fetch one idea's full fields (comments: `tracker: read comments`) | `getJiraIssue` (ideas project) | idea-spar |
| `ideas: create issue` | File a new idea, unlabelled | `createJiraIssue` (ideas project) | jira-story (idea mode, file) |
| `wiki: get page by id` | Fetch a page by its id - never search | `getConfluencePage` | onboarding (profile/state docs), any skill reading a wiki-hosted kb |
| `wiki: update page` | Full-replace or patch a page | update-page equivalent | onboarding (profile/state docs), session-log, kb-dream when `kb.kind: confluence` |
| `kb: search` | Search the knowledge base connector for matching files | `sharepoint_search` | action-sweep, idea-spar, kb-dream, session-log, action-list |
| `kb: read` | Read one kb file by path or resource id | `read_resource` | idea-spar, kb-dream, session-log, action-list, jira-story |
| `kb: write` | Create or full-replace a kb file, byte-checked where the connector requires it | `sharepoint_upload_file` | idea-spar, kb-dream, session-log, action-list, jira-story (destination only) |
| `calendar: list today` | Today's events only, local timezone window | `outlook_calendar_search` | briefing, action-list |
| `email: search` | Search mail for threads/mentions | mail-search equivalent | reply-draft, action-sweep, action-list, idea-spar (prior-statement sweep) |
| `email: sent` | List the user's own sent mail, for voice calibration | mail-sent equivalent | voice calibration |
| `notetaker: list meetings` | List recent recorded meetings | meetings-list equivalent | action-sweep (fourth source), briefing (prep lines), action-list, idea-spar (prior-statement sweep) |
| `notetaker: transcript` | Fetch one meeting's transcript | transcript-fetch equivalent | action-sweep, action-list, idea-spar (prior-statement sweep) |
| `codebase: search` | Search the connected codebase for a term or symbol | device-bridge or filesystem search | idea-spar (reality lens), action-list |
| `codebase: read` | Read one file from the connected codebase | device-bridge or filesystem read | idea-spar (reality lens), action-list (work) |
| `codehost: list merged pull requests` | List pull requests merged in a window that involve the user; read only | `gh` local CLI only - see "Local CLI first" | action-list (build) |
| `web: search` | General web search for market/competitor research | web-search equivalent | idea-spar (market lens), jira-story (idea mode) |
| `web: fetch` | Fetch one page by URL to re-read a quote | web-fetch equivalent | idea-spar (market lens re-fetch) |
| `browser: list tabs` | List the user's own signed-in browser tabs, creating one if none exist, and return a tab id | `tabs_context_mcp` (Chrome browser tools) | transcript |
| `browser: navigate` | Point one tab id at a URL | `navigate` | transcript |
| `browser: run page script` | Run a JavaScript expression inside a tab and return its value | `javascript_tool` | transcript |
| `browser: batch calls` | Run several browser calls in one round trip | `browser_batch` | transcript |
| `browser: read page` | Read the page's accessibility tree; the transcript skill forbids it on the recording page | `read_page` | transcript (forbidden use only) |
| `browser: page text` | Read the page's visible text; the transcript skill forbids it on the recording page | `get_page_text` | transcript (forbidden use only) |
| `shell: run command` | Run a local shell command, for example to append to a file | a shell or bash tool | transcript |
| `deliver file to user` | Hand a finished local file to the user | a file-delivery or present-files tool | transcript |
| `page: publish` | Publish (or republish in place) one self-contained HTML page and return a shareable link | an artifact or doc publisher | idea-spar (the pack) |

A category a skill doesn't use is simply absent from its `## Needs` - this table is the full catalogue across all the skills, not a per-skill checklist.

`notetaker` may be `service: none` (the user pulls transcripts by hand). That is "no such
source", not a failure: a skill skips every notetaker step silently, with no `ToolSearch`
and no "couldn't reach" note, and onboarding never fast-fails or asks on it. A one-word
"notetaker: none" in the run note is fine.

## Chat search forms

`chat: search messages` takes a free-text query plus filters. The forms the plugin relies on, in the reference (Slack-shaped) syntax; another chat service's connector maps them to its own equivalents at resolution time, and a form the connector cannot express degrades to "not searched" for that source, never to a guess:

| Form | Returns | Used by |
|---|---|---|
| `from:me after:<date>` | The user's own messages since the date; action-sweep reads these for first-person commitments ("I'll send", "I'll check", "leave it with me") | action-sweep |
| `with:me is:thread after:<date>` | Threads the user is a participant in; action-sweep keeps only those where someone else spoke last | action-sweep |
| `@<user> after:<date>` (the user's own mention) | Messages that mention the user; action-sweep keeps only those with no reply or reaction from the user | action-sweep |

A bot's posts (an app's DM notices, say) are hidden from search unless the call includes bots (Slack: `include_bots: true`), and even then their text comes back empty: the content is only in the message read with `chat: read channel`. Find the channel with the search, read it with the channel verb.

Every form is bounded by a cursor and returns permalinks, which is what `state.items` dedupes on. Where the tool has a separate `after` parameter taking a Unix timestamp (inclusive), action-sweep passes the cursor there rather than as `after:<date>` in the query. Thread bodies are never pulled into the calling skill's context; a `search`-tier subagent reads them and returns a short structured answer, per `token-discipline.md`.

## Resolution rule

Every category resolves to a concrete tool prefix through `state.machines[<machine_id>].tools.<category>`, populated once by onboarding step 4 (`onboarding.md`) via `ToolSearch` and cached there. **Prefixes never appear hardcoded in a skill.** A skill names the category and verb; the runtime looks up that machine's cached prefix and calls the resolved tool. When the cache is stale (a tool renamed, a connector swapped) onboarding's one re-resolution on failure refreshes it before any skill proceeds.

## Local CLI first, for tracker reads

When a run is local, a machine with a shell may also have the service's own command-line client installed and signed in. Its output is usually smaller than a connector's (it returns a summarised view and writes the full payload to a file instead of into context), so for the read verbs below the runtime calls the CLI first and keeps the connector for everything else. Today that means two CLIs: Atlassian's Teamwork Graph CLI (`twg`), for `tracker` and `ideas` when their `service` is a Jira flavour, and GitHub's CLI (`gh`), for `codehost` when its `service` is `github`. `codehost` has no connector, so for it the CLI is the only route and the fallback is degradation.

| Verb | CLI call (`twg`) | Notes |
|---|---|---|
| `tracker: search issues (JQL)` / `ideas: search issues (JQL)` | `twg jira workitem query --jql "<jql>" --limit <n> -o json --agent-fields @compact` | add `--fields <a,b,...>` when the skill needs fields beyond the compact set |
| `tracker: get issue` / `ideas: get issue` | `twg jira workitem get <key> [<key> ...] -o json --agent-fields @compact` | batches keys in one call; add `--comments`, `--remote-links` or `--full` only when the step reads them |
| `tracker: read comments` | `twg jira workitem comment query --issue-id <key>` | one issue at a time; `twg` has no cross-issue comment search |
| `codehost: list merged pull requests` (`gh`) | `gh search prs --merged --involves @me --merged-at ">=<window start>" --json number,title,url,repository,closedAt` | read only; never a write from this verb |

Rules:

- **Comments are read per issue.** A JQL search that requests the `comment` field returns only the newest few comments per issue, truncated, with mentions stripped of the account id, so it never counts as a comment read. Use `tracker: read comments`.
- **Reads only.** Every write verb (`create issue`, `add comment`, `wiki: update page`) stays on the connector, and so does `wiki: get page by id`, because the profile, state and kb documents it reads are written back in the same run and must round-trip through one backend.
- **Resolved per machine, never assumed.** Onboarding step 4 probes for the CLI and records the result in `state.machines[<machine_id>].cli` (see `onboarding.md`). A machine without a shell, without the binary, or not signed in (every cloud session and routine, today) simply has no `cli` entry and uses the connector, with no `Signed out` and no note.
- **Connector stays resolved.** The connector prefix in `tools.<category>` is still resolved and cached alongside, because writes need it and because it is the fallback.
- **Fall back once, silently.** If a CLI call fails (non-zero exit, an auth or contract error, or output that doesn't parse), make the same read through the connector and carry on; clear that machine's `cli.<category>` so later runs skip the CLI until the next probe. A CLI failure is never a fast-fail and never makes a section read `Signed out` while the connector works.
- **Read the summary, not the payload.** Use the output's `stdout_inline` block; when it is absent, read the `output_files.compact` file it names. Open `output_files.stdout` only for a field the compact view left out. Never print a whole payload into context (`token-discipline.md`).
- **Never set it up.** A skill never runs the CLI's `login`, `setup`, `upgrade` or install commands, and never passes a token as a flag. A missing or signed-out CLI is just "no CLI on this machine".
- **Quote shell-special arguments.** In PowerShell, `@compact` must be quoted (`'@compact'`), or the shell eats it as splatting and the flag arrives empty.
- `profile.tools.<category>.cli: off` opts a category out of the probe entirely.

## Degradation rule

A category that cannot be resolved (no service configured, `ToolSearch` finds nothing, the resolved tool errors on first call) makes the section of the surface that depends on it read `Signed out` - per the snapshot rule in `surface-protocol.md` - and **the run continues**. Losing `calendar` doesn't stop `tracker` from being read; losing `web` doesn't stop a note from being written with what's already in hand.

The one exception is an **identity-critical category** - one the run cannot proceed at all without (chiefly `chat` for surface access, since every skill's dispatch and reporting model depends on it, and whichever category resolves the profile/state documents themselves). Losing one of those fast-fails per `onboarding.md`'s fast-fail procedure: `runs[skill].status = fast-fail` with the note, stop - rather than limping through a run that can't record what it did.

## Tool names are hints only

Every name in the "typical tool names" column is illustrative, drawn from what the reference instance happened to be connected to. **These names must never appear in a `SKILL.md`.** A skill body writes `` `chat: update canvas` `` or `` `tracker: create issue` ``, never `slack_update_canvas` or `createJiraIssue` - the concrete name belongs only in `state.machines`, resolved at run time, so the same skill works unmodified against a differently-connected instance.

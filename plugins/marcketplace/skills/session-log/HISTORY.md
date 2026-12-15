# session-log - design rationale (for editors; not loaded at runtime)

## 2026-12-15 rating, went well, went less well (1.18.0)

The user asked for the eval to be a 1-10 rating plus what went well and what went less well,
each with suggestions and free text. Landed and Time were two coarse readings of one verdict;
a single rating is quicker to give and finer to read, and "what went well" was never asked, so
the notes held only the cost side. The question tool caps options at four, so the rating is
offered as four bands with a typed number recorded exactly; the bands are cut at the reading
thresholds (6 or lower negative, 7-8 neutral, 9-10 positive), so a band pick never straddles
a verdict. Went less well keeps Friction's options verbatim, so a friction pattern spanning
old and new notes still matches as text. Notes written before the change are not rewritten:
readers score them by their old rules, which `session-eval.md` keeps under "Older notes".

## 2026-11-18 the user's own verdict (Unreleased)

The user asked whether a session note records how they felt the session went: its quality,
whether it got them what they came for, whether it was worth the time. It didn't. The note
carried a rough duration Claude estimated and their tone feedback, and nothing else of
theirs. skill-health-check scores from behaviour the user leaves behind (corrections, edits,
ticks) and had no direct verdict to read; kb-dream's recurring-friction shape had only prose
to grep.

An attended log run now asks one short structured eval before writing (did it land, was it
worth the time, where was the friction) and records the answers verbatim in a sixth section,
`## How it went`, with the plugin skills the session ran so a rating can be attributed
(`references/session-eval.md`). It is asked only for the live conversation, never for an
archived transcript (a rating days later is a guess) and never unattended; a run that didn't
ask writes no section, so absence reads as "not asked", not "fine". skill-health-check gains
a "Session evals" evidence row (one negative attributed eval is amber, two red); kb-dream
treats friction on the same skill in two or more notes as recurring and leaves single
ratings to the health check. An independent review caught the first draft counting any
Friction pick as negative, which would have turned question-asking skills (jira-story,
idea-spar) red on good sessions: Friction is now context, never a negative on its own. The
Friction question also gained a `None` option, since the tool caps options at four and an
empty multi-select may not submit.

## 2026-11-10 neutral examples (1.14.0)

Note-naming and decision-vocabulary examples no longer cite a real migration or an external
frontmatter standard. No behaviour change.

## 2026-11-03 capture mode, absorbed from kb-note (1.11.0)

`kb-note` (one decision or reference fact into the knowledge base, from a ticked `kb-doc` or
`summarise` line) had four runs in total. Its job is now session-log's **capture** mode:
`references/capture-mode.md`, `capture-note-template.md`, `capture-worked-example.md` (moved
with history), plus a `## Handler mode` section. Log mode is unchanged and still never
dispatched; capture is a handler for those two categories only.

- **`voice_edits` owner: `session-log`.** The capture mode drafts the note, so it appends the
  entry (`{tag, register, draft_hash, sent_ref, recorded_at}`) in its own shard, exactly as
  `kb-note` did; `kb-dream` stays the one that compares and records `voice_verdicts`. Old
  entries are not copied: the `kb-note` shard is frozen and readers read it alongside this one,
  deduplicated by `tag` (state-schema's 1.10.4 to 1.11.0 row). `kb-dream` was the alternative, but it never drafts, and "one document, one
  writer, a drafter writes its own entry" is the rule the ledger already follows.
- Carried from the retired `kb-note` HISTORY (early version): a dead or empty source returns
  `blocked` and never a note built from the tick's wording; decision-shaped versus
  reference-shaped is judged from content, and the `type` is read from the live registry; a
  duplicate returns `done` with the existing note and never an edit; capture is not a
  two-tick mode because a note in the user's own knowledge base is additive and reversible
  (stated in the Handler mode so nobody "fixes" it by analogy with ticket filing); capture
  notes are `status: draft`; `generated.at` takes `org.timezone`, not UTC.

## 2026-11-03 write runs.session-log (1.10.3)

Step 8 wrote only `cursors.session-log.last_pending_processed`, so the skill never recorded a
run. Its shard ended up with an improvised `{status, at, note}` that readers keyed on
`last_run_at` (briefing's Runs block, vault-pulse heartbeats) could not see. Step 8 now
writes `runs.session-log: {last_run_at, status, machine, note, ref}` every run, per
`state-schema.md`, as `onboarding.md` step 6 already required.

- 1.10.2: a session that ran session-log inside itself is not queued for a second write-up.
  In one drain, two of the three queued sessions had written their own notes; one was queued
  because the sweep only counted a `Skill` tool call and not the `/session-log` slash command,
  the other because SessionEnd checked nothing. Both hooks now share the sweep's `assess`, and
  the digest prints a coverage block so a queue left from before still resolves in one look.
  `python3` can be the Windows Store stub, so the skill's commands probe as the hooks do.

- The "is this worth a note" gate exists because the source knowledge base's own conventions warn
  against notes nobody links to and against letting capture accumulate. Unchanged in the
  port.
- The type-registry cautionary tale is the single most important behaviour this skill
  carries: it once asserted a note type was unregistered from a cached snapshot bundled as
  a reference, when the live registry file had already been updated the day before, and
  the mistake cost a log correction entry. Generalised into `shared/kb-conventions.md`'s
  "The type registry and its single authority" section, and restated prominently in
  `SKILL.md` step 3 rather than only in a reference file, because it is the one mistake
  this skill must never repeat quietly.
- The real-timestamp-with-offset caution (system clock, never memory, because the UTC
  offset changes across daylight saving) is unchanged in substance.
- The maintenance contract's "the log is append-only, a stale line is corrected in the same
  turn" rule is unchanged, now pointing at `kb-conventions.md`'s shared statement of it
  rather than restating the full reasoning.
- `SessionEnd` cannot invoke a model or block the session, so the hooks are split across
  `SessionEnd` (archive only) and `SessionStart` (report the backlog) rather than attempted
  as one hook. This reasoning is preserved in full in `references/hooks-setup.md`.

## 2026-09-22 port to marcketplace

Renamed from `session-log` (source skill of the same name; no rename needed). Ported per
`PORTING.md`.

**Behaviours carried over, unchanged in substance:**
- The "is this worth a note" gate.
- The type-registry live-authority rule and its cautionary tale.
- Real-timestamp-from-system-clock, with the daylight-saving offset caution.
- The four-section note body (Decisions, Changes, Facts and corrections, Open threads),
  with corrections given their own bullet prefix.
- `generated`/`verified` handling when a session edits an existing note, including the
  "leave `verified` alone, but say so in the Changes table" behaviour.
- Propose-don't-make for topic-note edits, the asymmetry-of-cost reasoning, and the
  same-live-session update-in-place exception.
- The Decision Record vocabulary (`decision_status`, `jira`, `owner`, `deciders`,
  `date_raised`, numbered `##` sections).
- Linking rules (relative markdown only, no wikilinks, broken forward-references are fine)
  and the names-check-before-you-write discipline.
- The pending-sessions queue: archive on `SessionEnd`, report on `SessionStart`, process
  oldest first, move `pending/` -> `archive/`, judgement on grouping same-day sessions.
- `read_transcript.py`'s changed-vs-read-only file separation and its tolerance of unknown
  transcript line shapes.

**Behaviours generalised:**
- The vault's specific frontmatter/tag/type/linking rules moved to
  `shared/kb-conventions.md`; this skill's `references/` now hold only what's genuinely
  session-note specific (the four-section body, the Decision Record vocabulary, the
  propose-don't-make mechanics) and point at the shared file for everything else. Most of
  the old `references/vault-conventions.md` (the six-key coverage table, the type-value
  inventory, the tag-cluster counts, the actor/provenance discussion) is now redundant with
  `kb-conventions.md`'s frontmatter contract and provenance rule - dropped rather than
  copied, since duplicating it would let the two drift and reintroduce the exact
  cached-vs-live failure mode this skill exists to avoid. Nothing substantive was lost: the
  frontmatter-contract table, the provenance/`generated`-vs-`verified` rule, the type-
  registry live-authority rule, the index/log maintenance contract, dated-file naming and
  the transient-drafts contract all now live in `kb-conventions.md`, generalised rather
  than restated.
- `.utility/`'s never-indexed, never-curated status is inherited from `kb-conventions.md`
  rather than restated; `references/pending-sessions.md` only adds what's specific to this
  skill's own use of it (the pending/archive move, the cursor).

**Hooks, scripts and the pointer-file convention:**
- `source/session-log/scripts/archive_session.py` and `pending_sessions.py` hardcoded a
  single org-specific cloud-synced vault path as a fallback candidate (lines 29-35 and 26-30
  respectively, per `PORTING.md`'s own pointer). Removed entirely. Both scripts now resolve
  their archive directory as: `SESSION_LOG_DIR` env var, then a pointer file at
  `~/.claude/marcketplace/session-log-dir.ref` (a single line, the resolved local path),
  then a local default (`~/.claude/session-log`). The pointer file is written by the
  `SKILL.md` flow's step 1 the first time it resolves the kb's local root - this mirrors
  `shared/onboarding.md`'s own env-var-then-pointer-file pattern for locating the profile
  document, applied here because the hook scripts run standalone with no tool access and
  cannot do kb discovery themselves.
- `read_transcript.py` had no vault-specific hardcoding, but its `--list` default and
  `archive_session.py`'s resolution logic were inconsistent (`SESSION_LOG_PENDING` vs
  `SESSION_LOG_DIR`). Harmonised: `--list` now tries `SESSION_LOG_PENDING` first (an
  explicit override, unchanged), then falls through to the same `SESSION_LOG_DIR` ->
  pointer-file -> default chain the other two scripts use, rather than jumping straight to
  a bare local default.
- All three scripts were run standalone after porting, with no MCP/tool context: with
  `SESSION_LOG_DIR` set, with only the pointer file set (no env var), and with neither set
  (falls through to the local default and behaves as a quiet no-op, per the source's
  original design). All three paths worked as intended - see this run's report for the
  exact commands.
- `plugins/marcketplace/hooks/hooks.json` wires both hooks via
  `${CLAUDE_PLUGIN_ROOT}/scripts/<name>.py`, replacing the source's hand-edited
  `settings.json` instructions. The Windows-path variant and the `matcher` note from the
  source's install section were dropped as installation footnotes no longer relevant once
  the plugin resolves its own root.

**Not a handler.** Per the task brief, `session-log` never appears in
`handler-contract.md`'s category table and carries no `## Handler mode` heading - it runs
on the user's own invocation or the pending-sessions queue, never on a surface tick.

**Decisions made where the source skill was silent:**
- **Who writes the pointer file, and when.** The source never had this problem (a single
  hardcoded path). Decided: the skill itself writes it, on step 1 of every run, once the kb
  root is actually resolved - not onboarding, since onboarding's own pointer-file
  convention is scoped to the profile document, not to a skill-specific local cache. Open
  question for the orchestrator: whether a second skill that also needs a local kb path
  cache should reuse this exact pointer file name/shape, or whether each skill should own
  its own - I used a skill-specific filename (`session-log-dir.ref`) rather than a shared
  one, on the assumption that a shared kb-local-root cache doesn't yet exist as a documented
  convention anywhere in `shared/`.
- **`known_fact_errors` as an optional Need.** `profile-schema.md`'s key-by-key table lists
  only `kb-dream` as a reader. This skill's source content (the vendor-name correction, the
  "Names - check before you write them" section) reads as exactly the standing-correction
  use case `known_fact_errors` exists for, distinct from `people_confusions`'s name-
  collision scope. I listed it as optional in `## Needs` rather than silently expanding the
  schema (frozen for this run) or inventing a new key - flagging here per `PORTING.md`'s
  "Inventing profile keys" caution. See `profiles/extract/session-log.local.md`'s notes
  section for the exact source lines.
- **`kb.tag_hints`'s real value includes a product codename**, per
  `vault-conventions.md`'s tag-cluster counts. Recorded faithfully in the extract file
  (which is not scrub-checked, per `PORTING.md` step 11) with a note explaining the
  fictionalisation, per the extract/fictionalise split `PORTING.md` step 1 describes;
  every ported reference uses a placeholder cluster instead.

**Nothing was dropped without a generalised home**, except the vault-conventions.md
inventory tables named above (type-value counts, six-key coverage percentages, tag-cluster
counts, optional-key-usage counts) - these were observational snapshots of one vault's
current state, exactly the kind of thing the type-registry rule warns against trusting as
ongoing fact. Their *lessons* (all six frontmatter keys, always; reuse tags; provenance
semantics; type registry is live-only) survive in `kb-conventions.md`; their specific
counts do not, because a count from one audit of one vault is not a rule any other
knowledge base should inherit.

**Open questions for the orchestrator**, beyond the two flagged above:
- `kb.log_size_cap_kb.writers` is not extractable from this source skill at all (see the
  extract file's notes). The schema default (20 KB) is used implicitly by pointing at
  `kb-conventions.md`'s log-size-cap rule; flagging in case `kb-dream`'s own port (running
  concurrently in this same wave) supplies a real observed value worth reconciling against.
- The pointer-file naming decision above (`session-log-dir.ref`, skill-specific rather than
  a shared kb-local-root cache) is a judgement call with no precedent in `shared/` to check
  it against - worth a second look once more than one skill needs local-path caching for a
  standalone script.

## 2026-09-25 canvas redesign (1.1.0): every tick means yes, do it

No behaviour change beyond linking the shared token discipline from its Budget.

## 2026-10-07 state shards

The state page passed 49 KB and a full-body-replace write became unsafe to re-type, so `cursors` move to its own shard. See `shared/state-schema.md`, "Shards".

## 2026-10-09 skill-eval (red health): sweep for unlogged sessions, capture tone (1.4.0)

A capture audit of one week found about six substantive sessions with no note and no
archived transcript: the `SessionEnd` hook was broken for part of the week, and sessions
closed by killing the window never fired it. The queue only ever held what the hook saved,
and nothing looked for the rest. `pending_sessions.py` now sweeps recent transcripts on
`SessionStart` and queues substantive, uncovered ones (`references/pending-sessions.md`).
The threshold is deliberately conservative (6 typed messages and a write, or 15 typed) so
the queue doesn't fill with lookups; the dry run against that week queued every session the
audit named and skipped the trivial ones. The sweep's cursor is a local file, not state,
so the hook stays a bare script with no connector access.

The same audit found tone corrections the user gave in sessions filed under Decisions, or
nowhere, and so never reaching the voice registers. The note gains a fifth section, Voice
and tone feedback, verbatim, which kb-dream routes to the edits ledger.

## 2026-10-26 a queue nothing drained (1.10.0)

A whole-system troubleshoot found the queue at dozens of files and no recent session note,
so a dream pass had nothing to curate and vault-pulse had been red several runs.
Four causes, each fixed where it starts:

- **Nobody drains it.** The hooks only fill the queue, and the SessionStart nudge said not to
  raise it "unless large or old" without defining either, so no session ever offered. The
  nudge now names its edges (5 sessions or 3 days, vault-pulse's amber) and past them tells
  the session to offer the drain once. `scripts/run_session_log.py` runs the skill headless
  for a scheduler, so the queue no longer depends on anyone remembering; hooks-setup.md,
  "Draining on a schedule".
- **One file per end, not per session.** A worktree or background session ends many times
  and every copy was the full transcript: dozens of files held a handful of sessions, over 100 MB in a
  synced folder. `archive_session.py` and the sweep now replace an older pending copy of
  the same session. `archive_session.py` carries the *earliest* `tail_after` of the copies
  it replaces, or none if any had none (a review caught a first draft that kept the latest,
  which would have dropped an older copy's unwritten content); the sweep rebuilds its tail
  from `archive/` only. `queued_since` survives replacement, so a long session's backlog
  age doesn't reset on every end.
- **Re-opening an old session re-queued it.** SessionEnd fires again with a few bytes of
  bookkeeping and no new message; one session was archived six times. The archiver
  now skips a session when the bytes appended since its newest copy hold no user turn. It
  counts turns in the appended part only (never reading the copy, which may be cloud-only
  in a synced folder) rather than comparing timestamps, so a format change can only cause
  an extra copy.
- **`read_transcript.py` died on emoji** under a Windows cp1252 console. It now writes UTF-8.

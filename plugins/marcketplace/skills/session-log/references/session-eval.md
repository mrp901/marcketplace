# Session eval

The one place the user rates a session themselves. Every other signal the plugin reads
(corrections, edits, ticks, outcomes) is behaviour the user left behind; this is their direct
verdict on the session - a 1-10 rating, what went well and what went less well - captured
while they still remember it. skill-health-check reads it as evidence
(`../../skill-health-check/references/evidence-gathering.md`, "Session evals") and kb-dream
reads it for recurring friction (`../../kb-dream/references/signal-extraction.md`).

## When to ask

All of these, or don't ask:

- Log mode, not capture mode.
- Interactive: no `unattended` token (`../../../shared/onboarding.md`, Step 0).
- The note is for the live conversation. An archived transcript from the pending queue is
  never rated, even in an attended drain: a rating given hours or days later is a guess.
- The gate passed and a note is being written. With no note there is nowhere to record it.

Ask once, after gathering (Flow step 2) and before writing, in a single call to the
interactive question tool, never as a markdown list. It should take under 15 seconds.

## The questions

| Header | Question | Options |
|---|---|---|
| Rating | How would you rate this session, 1 to 10 (10 is best)? Pick a band, or type an exact number under Other. | 9-10 · 7-8 · 5-6 · 1-4 |
| Went well | What went well? (multi-select) | Right first time · Saved me time · Good calls without asking · Nothing stood out |
| Less well | What went less well? (multi-select) | None · Too many questions · Rework or wrong assumption · Slow tools or retries |

The tool caps options at four, so Rating offers bands, and its question text invites an exact
number in the free-text option: ask it as written. An empty multi-select may not submit,
which is why each multi-select has a "nothing" option. Don't mark any option as recommended:
the user rates, the skill doesn't lead.

**Free text.** Both "went" questions invite it: the suggestions are there to save typing, not
to limit the answer. Whatever text comes back - a typed free-text answer, or a note added to a
pick - goes, verbatim, in **Said**, prefixed with the question's header when more than one
question carried text (`Less well: "..."`). Never map free text onto an option label. A typed
answer to a "went" question is recorded as `other` alongside any picks; a typed Rating is
recorded as the number when it is a whole number from 1 to 10, otherwise as `other`. A
"nothing" option (`none`, `nothing stood out`) is recorded only when it is the sole pick;
picked alongside anything else, drop it.

## Recording

The note's `## How it went` section, shape in `note-template.md`. Rating is `<n>/10` for a
typed number or the band as picked (`7-8/10`); the "went" answers use the option labels as
given, lower-case, so a reader can match them as text: `**Rating:** 7-8/10 · **Went well:**
saved me time · **Went less well:** too many questions, other`.

**Reading a rating.** 9-10 is positive, 7-8 neutral, 6 or lower (the 5-6 and 1-4 bands
included) negative. **Went less well** is where the cost was, not a verdict: it never makes a
session negative on its own, exactly as Friction never did.

**Older notes** (before 1.18.0) carry `**Landed:** · **Time:** · **Friction:**` instead.
They stay as written, are never rewritten to the new shape, and readers score them by the
rules they were written under: `Landed: partly`/`no` or `Time: took too long`/`not worth
it` negative; `Landed: yes, fully` with `Time` faster or about right and Friction `none`
positive; `mostly` neutral; Friction is the old **Went less well**. A value that is not an
option label (`borderline`, a typed phrase) is context, like `other`.

**Skills run** lists the plugin skills actually invoked in the session (by skill name, from
the conversation), so a rating can be attributed. It never lists session-log itself, which
runs every eval and would make every rating ambiguous. A session that ran none says `none`.

**A second log run in the same live session** updates the note in place
(`proposed-followups.md`). Ask the eval only if the note has no `## How it went` yet;
otherwise keep the section as it is, in whichever shape it was written.

If the user dismisses or skips the call, write nothing: no section, no placeholder, no
inferred rating. A free-text comment about how the user's writing should read also goes in
`## Voice and tone feedback`, per that section's rule; a comment correcting a fact also goes
in `## Facts and corrections`.

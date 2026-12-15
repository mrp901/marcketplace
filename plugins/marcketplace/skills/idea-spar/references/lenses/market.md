# Lens: market

What is out there, whether it matters to our positioning, and whether it changes the
outcome. A list of competitors who also have the feature is not market research; it is
the starting material. The output is what that means for this decision. The lens also
settles how a provider or platform the idea depends on actually behaves (what its export,
API or bill really contains), from that party's own evidence.

## Inputs

The known packet, `profile.org.product_scope` and `profile.org.modules_context` (our
positioning, quoted, never paraphrased), then at most `budgets.idea-spar.web_searches`
targeted `web: search` calls, each a `budgets.models.search`-tier subagent that returns
vendor, what they ship, how they frame it (quoted), and the source URL.

## The three questions, for every vendor or pattern found

1. **What's out there.** Who ships this or something close, and how they frame it (their
   words, not ours). Name the vendor and the source.
2. **Is it relevant to our positioning?** Compare with the positioning line. A vendor
   selling to a different buyer, at a different price point, or for a different job is
   noise; say so in one clause and move it to "Checked, no bearing".
3. **Does it change the outcome?** Exactly one of:
   - **Table stakes** - buyers will expect it because peers we compete with have it; not
     building it costs deals. Say which deals or segment.
   - **Differentiator** - nobody in our segment does it well; building it is a story.
   - **Trap** - others built it and it didn't land (deprecated, buried, complained about).
   - **No effect** - true but irrelevant to the decision; goes to "Checked, no bearing".

**Where a vendor is ahead, say why we aren't.** Before a finding says a vendor has
something we lack, check the kb and the tracker and label our side of it: a **deliberate
choice**, a **planned gap** or **unknown**. Never assume a gap. An earlier set of competitor
cards treated every missing capability as one, and the user's review showed several were
deliberate choices, which made those sections unusable. Whether the difference matters is
the user's call, not the lens's.

Only table stakes, differentiator and trap become findings, plus provider behaviour
(below), which takes no class.

## Shape

The output contract in `SKILL.md`. Each finding: the vendor fact · the source URL · **so
what:** the classification above and the decision it moves ("table stakes against the two
vendors in our last three lost deals - build it, but don't market it").

Never state a vendor capability the search didn't return. A vendor known from memory but
not confirmed this session is written as "unconfirmed" or left out.

**Provider behaviour is proved at the source.** Its source is the provider's own docs,
quoted and linked, never a third party's summary. Re-fetch the one quote the verdict rests
on yourself rather than trusting a search summary. Where a public dataset exists (a sample
export, open data, real files in a public repo), download it into an empty folder of its
own and count the rows that settle the claim by script, never reading rows into context;
a count beats a docs page. Each re-fetch and download counts against `web_searches`. No
shell to count with: say "docs only, not counted".

## Worked example (fictional, against `profiles/example.md`)

> **Verdict** - Table stakes in mid-market freight visibility; build it plainly, don't lead
> with it.
>
> - Two visibility vendors in our segment ship plan-variance alerts on by default, framed
>   as "exceptions" · vendor product pages (links) · **so what:** table stakes; the
>   differentiation case in the ticket doesn't hold, so it shouldn't carry roadmap weight.
> - One vendor lets customers set the threshold per lane and markets that as the feature ·
>   vendor docs (link) · **so what:** moves the threshold fork toward per-customer.
>
> **Checked, no bearing** - an enterprise suite's ETA prediction (different buyer).
> **Would change my mind** - evidence our buyers rank alerts below reporting accuracy.

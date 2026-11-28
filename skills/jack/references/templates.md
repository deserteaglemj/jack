# Run file templates

Paths are relative to the run folder `<project>/.jack/<feature-slug>/` unless they start with `.jack/`. Keep every heading; write `none` under an empty one.

## state.md

```
# <feature title>

Mode: auto | interview | size-gate
Stage: interview | ground | tickets | build | check | look-back | finished
Run: active | paused | finished
Integration branch: <branch, or none>
Worktree: <path, or none>
Tickets approved: <date> by the owner (one approval) | by the owner (last round) | auto | size gate | self-checked, or no
Page: <run folder>/page.html, or none: no shell
Next: <one concrete action>

| # | Title | Blocked by | Status |
|---|---|---|---|

## Converge
<each Done means line: pass or fail, with the check and its result>

## Handoff
<written on pause: what was in flight, what was tried and failed, the next command>
```

## intent.md

```
# Intent: <title>

**Goal:** the outcome a person can see, in one or two sentences.

**Done means:**
- <a check someone can run, and the result that passes>

**Locked:** decisions the owner made, in his words, or that the request text or a project file states. One line each, with its source.

**Discretionary:** choices the agent may make. Each choice made is a ruling (`R<n>` from rulings.md).

**Stops for the owner:** real stops this work needs, one line each, or none.

**Given up:** the best alternative not chosen and the downside accepted, one line each, from `research.md` (the approaches not picked, "Strongest case against") and the challenges in `rulings.md`; or none.

**Not now:** left out on purpose (deferred).

Approved: <date> by the owner | by the owner (last round) | auto (rulings R1 to R<n>) | size gate
```

A size-gate intent is three lines (Goal, Done means, Not now) plus the `Approved:` line.

## research.md

Written before `intent.md` by `research-step.md`.

```
# Research: <title>

## Unknowns
- U<n>: <what the plan depends on and nobody knows yet>

## What we found
- F<n> [verified | cited | assumed] <finding> (<file, link or "nothing checked it">; as of <date>) answers U<n>

## Prior art
- <who did this before, and what to take from it> (<link>; as of <date>), or "none found" with the searches run

## Skills
- S<n>: <skill name> (<path of its SKILL.md>; fit <0 to 1 from jack:scout, or unjudged>): research | build | check: <what it is for in this run>
- No skill fits: <need>
- Searches run: <each jack:scout call with its needs, or the no-scout-engine line>

## Approaches
- A<n>: <the approach>. Costs: <time, money, dependencies>. Risks: <what can go wrong>. Rests on: F<n>, S<n>

## Pick
A<n>, because <reason, citing F<n>>. Strongest case against: <one sentence>.
```

## facts.md

```
# Facts: <title>

## Sources read
- <file, doc, command or link>: what it settled

## Claims
- [verified] <claim> (<file:line, or the command you ran>)
- [cited] <claim> (<link or path>; not run)
- [assumed] <claim> (nothing checked it yet)

## Code map
- <path that exists>: <symbol or lines>, why the work touches it

## Do not
- <method, parameter, path or pattern that looks right and does not exist or must not be used>: what to use instead

## Past decisions
- <decision from an earlier run, memory or project file>: <source>
```

## issues/<NN>-<slug>.md

```
# <NN>: <title>

**What to build:** the behaviour this makes work, from the user's side.
**Blocked by:** <numbers>, or None
**Status:** ready
**Facts:** the lines of facts.md this relies on
**Skills:** the skills to load before this ticket's work, each as `S<n> <name> (<path>)` from research.md, or none

**Tested at:** for code, the public interface the tests go through. For work that is not code, write **Proved by:** the check that proves it.
- [ ] Pass criterion 1 (a check someone can run)
- [ ] Pass criterion 2
```

A ticket written after the tickets stage (a converge ticket, a stop split out mid-build) copies the `**Skills:**` line of the ticket or Done means line it came from. Whoever changes a ticket's work later (a merge fix, a review patch) loads that ticket's skills first.

Lines added while working: `Red: <test command> failed with <message>` (code, before the first line of the fix), `Waiting on:` (blocked), `Proof:` (done), `Skills used: <each skill loaded for the ticket>` (written with `Proof:` when the ticket's `**Skills:**` line names any), `Loops: <n>` (bad-plan rebuilds), and from the debug skill `Debug log:`, `Debug proof:` and `Pitfall candidate:`.

## rulings.md

```
## R<n>: <decision in a few words>
- Where: <stage, ticket number>
- Question: <the open question, and who raised it (builder check, review, the work)>
- Ruling: <what was chosen>
- Why: <the reason, with its source when one exists>
- Cost if wrong: <what breaks, and what it takes to undo>
- Challenge: <the opposing case in one sentence>. Verdict: keep | change, <reason>. Result: kept (answered by F<n>) | pick changed to <option>   (costly-to-undo rulings only)

## C<n>: challenge of <question, for example Q2 of round 1>
- Pick: <the recommended answer before the challenge>
- Opposing case: <one sentence>
- Verdict: keep | change, <reason>
- Result: kept (answered by F<n>) | pick changed to <option>
```

## map.md

Written only on the Map path (the interview's Map section).

```
# Map: <title>

## Destination
<what the end of this map looks like: the spec, decision or change, in one or two lines>

## Notes
<the domain, files every session should read, standing preferences for this effort>

## Decisions so far
- [<decision ticket title>](decisions/<NN>-<slug>.md): <the answer in one line>

## Not yet specified
- <a question you can see coming but cannot yet phrase sharply>
```

## decisions/<NN>-<slug>.md

```
# <NN>: <decision title, by which every file and message names it>

**Question:** <the one decision this settles>
**Blocks:** <decision titles or work this gates, or none>
**Blocked by:** <decision titles that must settle first, or None>
**Options:**
- <option>: <what it changes>
**Research:** <research.md lines, F<n> and A<n>>
**Status:** open | settled
**Answer:** <the answer, who gave it (the owner, or R<n>), and the date; blank while open>
```

## deferred.md

```
- <finding> (from <which review>, ticket <NN>): why it waits, and what it would take
```

## summary.md

```
# Summary: <title>

Shipped: <ticket, one line, link to its file, its Proof line, its Skills used line when present>
Blocked: <ticket, its Waiting on line>
Rulings: <R<n>: decision; cost if wrong>
Unproven: <what was not checked, and why>
Deferred: <link to deferred.md, count>
Lessons: <pitfalls added, lessons recorded, or "none qualified">
Filed: <decision log entries, glossary terms, pages and backlog lines written, each with its home path, or none>
Dates: <each dated follow-up: date, item, and where it went (calendar event or backlog line), or none>
Code: <integration branch, base commit, or "not code">
```

## Final report

Before writing it, open every ticket file whose status is `done`: one with no `Proof:` line is not done, so set it back to `in-progress` and finish or block it first.

The last message of every run, in every mode. Copy this layout: the first line, then these six labels (seven parts in all), each exactly as written, in this order, every time. An empty part still appears, with "none" after its label. The message ends on a statement, never a question or an offer.

```
<what shipped, in one sentence>

**Shipped:** ...
**Rulings:** ...
**Blocked:** ...
**Unproven:** ...
**Dates:** ...
**Where:** ...
```

The **Where:** part is the last thing in the message. Write nothing after it: no offer, no "if you want", no "tell me to", no suggested next step. What the owner could do next belongs in the Blocked part, as the `Waiting on:` line.

What goes under each:

- Line 1: what shipped, in one sentence.
- **Shipped:** each `done` ticket on its own line, followed by its proof copied word for word and starting with the literal label `Proof:`, then its `Skills used:` line when that names a skill.
- **Rulings:** every `R<n>`: the decision, and its cost if wrong.
- **Blocked:** each `blocked` ticket on its own line, followed by the literal label `Waiting on:` and who or what it waits on, copied from the ticket.
- **Unproven:** each Done means line or check that did not run or did not pass, and why.
- **Dates:** each dated follow-up on its own line: the date, the item, and where it went (an event on the owner's own calendar, or a dated line in the backlog home).
- **Where:** the integration branch and `base.txt` commit (or "not code"), and the path of `summary.md`.

Project-wide files (`.jack/homes.md`, `.jack/INDEX.md`, `.jack/pitfalls.md`, decision log, glossary and backlog entries): `templates-project.md`.

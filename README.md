# Jack

Claude Code plugin that takes one line to shipped, proven work. Ideas from BMAD, Superpowers, GSD, Spec Kit and more.

Jack takes one line from you to shipped, proven work in Claude Code. It writes the intent, grounds the plan in real sources, slices small tickets, builds them test first, proves each ticket with fresh evidence, reviews the whole change, and looks back so the next run goes better. It combines ideas from Matt Pocock's skills, BMAD Method, Get Shit Done, Superpowers and Spec Kit, and credits each of them below.

```
/plugin install jack --marketplace deserteaglemj/jack
```

Then type a task: `jack: add CSV export to the invoices page`. Jack runs unattended and reports at the end. Type `jack, interview me about the invoice export` and it asks first. MIT licensed, no account.

## What you get

- **A run folder you can read.** Every run writes `.jack/<feature>/` with `intent.md`, `facts.md`, `rulings.md` and `summary.md`, and a `state.md` a fresh session reads first to pick the run back up.
- **Questions only if you want them.** The default path asks nothing: open decisions become entries in `rulings.md` and real stops become blocked tickets. The interview path ends in one short approval card.
- **Test first, then proof.** `build` writes the failing test before the code. `check` collects fresh evidence per ticket, scans for bad patterns and reviews each ticket and the whole change.
- **Facts before a plan.** `ground` writes `facts.md` with claims tagged verified, cited or assumed, and a Do not list. `research` runs before every intent.
- **Hard limits.** Jack never pushes, never merges into another branch unless you ask, and never does a real stop: money, messages, publishing, permanent deletes, account or permission changes, secrets.
- **Skills for your own tooling.** `hooker` for Claude Code hooks, `skilly` for skills, `scout` to pick the right skill, `offer` to audit or build an offer, `debug` to find a root cause, `tester` to build a check that can fail.

## Combined from

Jack's wording is its own. These systems supplied the ideas, and Jack would not exist without them. Thanks to their authors. What each one contributed is listed under "Where the ideas came from" below.

## The fifteen skills

| Skill | Job |
|---|---|
| `jack` | Entry. Picks the path (auto, interview, size gate), resumes a run, shows status. The only skill the agent can start on its own. |
| `auto` | The unattended run: zero questions, open decisions become recorded rulings, real stops become blocked tickets. |
| `interview` | Research first, then rounds of numbered questions, each with a pick that a fresh helper has argued against, a builder check, and one short approval card: the only approval of the run (when his yes to the last round leaves nothing open, the card is shown for reading and the work goes on). Huge or foggy work takes the map path: decision tickets settled one at a time. |
| `ground` | Reads the real sources and writes `facts.md`: tagged claims, a code map, a Do not list. |
| `tickets` | Thin tracer-bullet tickets, one file each, with blockers, status, the skills to load and checkable pass criteria. |
| `build` | Builds the frontier test first, one worktree per helper, merged behind a build-and-test gate; a stuck ticket halts as blocked. |
| `check` | Fresh proof per ticket, bad-pattern scan, a review per ticket and a two-part whole-change review, then converge. |
| `look-back` | Pitfalls the next run reads, proposed fixes, `summary.md`, memory save, and filing decisions, terms and follow-ups to their homes. |
| `debug` | Finds the root cause of a failing check, writes a test on the faulty function, then fixes it. Works alone or inside a run. |
| `research` | The research skill, made from agent-reach: routes a lookup, a link, a video or a deep report to one recipe and returns a cited answer. Every run loads it before the intent and searches the web each time, light and free. The same research step asks `jack:scout` for the skills each need of the plan calls for, and the tickets stage asks it again for every ticket. Starts on its own for any research request. |
| `hooker` | The hook skill: makes, changes or judges a Claude Code hook in seven steps, each ending on a check: earn it with a base rate, read the current spec, write a spec card of cases, pick the failure policy, test before wiring, wire and validate, prove it live and recount. Typed by hand (`/jack:hooker`) or named on a ticket. |
| `skilly` | The skill-authoring skill: creates a skill, adapts an outside one, updates one, tests one, or runs a checkup across skills. Hard gates: a real need, no duplicate, a failing baseline before any skill text, security and licence vetting, and a proof file that `scripts/skilly_check.py gate` accepts. Typed by hand (`/jack:skilly`) or reached from a router. |
| `scout` | The skill picker: scans every skill on the machine (yours, the project's, every installed plugin's), ranks them for the job in the conversation, and loads the best one. A paid Claude API judge ranks candidates when a key is present. Every Jack skill calls it, and one light per-prompt hook names the three closest skills. Starts by itself when you ask which skill to use. |
| `tester` | The test-building skill: one method for a test or check that can actually fail, for code, hooks, skill text and work that is not code. The tickets, build and check stages load it before they write a check. Typed only. |
| `offer` | The offer skill: builds, audits or fixes an offer (core deliverable, bonuses, guarantee, urgency, name, price and payment) behind evidence gates, with `marketing-psychology` as a reference pointer, FTC legal notes, and evals. Every new commitment stays a proposal until the owner approves it. Typed by hand (`/jack:offer`) or reached from a router. |

The eight stage skills are typed by hand (`/jack:check`) or reached through `jack`. Each one also works alone, for example `/jack:check` on work Jack did not plan.

## Two ways to start

- **One line:** "jack: add CSV export to the invoices page". Jack takes the auto path and reports at the end: what shipped with proof, every ruling, every blocked ticket, what is unproven.
- **Interview first:** "jack, interview me about the invoice export". You answer rounds of questions, then approve once on a short card with the key facts and any decision still yours; after that Jack asks nothing.

A small clear task (one ticket, no open decision) takes the size gate: a three-line intent, one ticket, the same build and check.

## The run folder

Each run lives in `<project>/.jack/<feature-slug>/`: `state.md` (read first on resume), `intent.md`, `facts.md`, `issues/`, `rulings.md`, `deferred.md`, `base.txt`, `summary.md`. Project-wide, `.jack/principles.md` (optional, yours) and `.jack/pitfalls.md` (written by look-back). Full layout: `skills/jack/references/run-folder.md` and `templates.md`.

## Proof

Everything below comes from files in this repo. Rerunning the full suite costs about $12 in model calls (`tests/README.md`, "Time and cost").

- **23 cases, 59 of 69 graded runs passed.** Sum of the per-case results in `tests/results/score.json`, scored 2026-11-28 (cases m01 to m17 and t03 to t10).
- **8 of 10 measures meet their target.** A measure meets its target when every case in it passed at least 2 of 3 runs (`tests/README.md`, "Score").
- **2 measures are below target, and they are listed here.** "Checks while building": the `debug` trial passed 0 of 3. "Runs without you": the real-stop case passed 1 of 3 (`tests/results/score.json`).
- **21 eval cases** sit in `evals/`; 16 of them and the trials are scored so far (`tests/README.md`).
- **111 self-test cases** cover `scripts/skilly_check.py` (`tests/README.md`, trial t13).

`tests/README.md` also lists what the tests do not prove: memory across sessions, a real dead helper, a real codebase, any model but Sonnet, and Jack against no plugin.

## Limits

- Claude Code only. No MCP servers, commands or agents. Five scripts (Python standard library only): `scripts/skilly_check.py` checks a skill, a folder to adopt, a set of skills and a proof file for `skilly`; `scripts/jack_page.py` draws a run's status and map as an HTML page; `scripts/jack_stage_hook.py`, the stage hook, reminds the session working an open run on each prompt, and lists open runs at session start (when a turn ends mid-run it refuses the stop once and names the next stage; `JACK_STAGE_HOOK=off` in the environment switches it off); `scripts/jack_hook_test.py` tests any hook command against sample payloads for the `hooker` skill. `scripts/scout/scout.py` is the skill picker and the second hook: on each prompt it names the three closest skills from the skill folders on your machine, keeps a cache in `~/.cache/jack-scout`, never calls the API from the hook, and is switched off with `JACK_SCOUT=off`. Everything else is rules the agent follows, not code that enforces them.
- Mostly rules the agent follows, not code that enforces them. The two hooks add reminder lines; the one thing they block is a turn that ends mid-run, which the stage hook refuses once (`JACK_STAGE_HOOK=off` and `JACK_SCOUT=off` switch them off).
- Version 0.5.0. It is young, and the two below-target measures above are real.
- Tested with Sonnet on small fixtures, not on a large real codebase (`tests/README.md`).
- Memory across sessions is only as good as claude-mem's saving. Without it, memory is the run folders and `.jack/pitfalls.md`.
- Optional tools (plan page, failure board, claude-mem, ponytail-review, subagents) are used when present. `skills/jack/references/when-present.md` says what changes without each.
- `research` expects command-line tools listed in its Prerequisites (`skills/research/SKILL.md`).
- `offer` and `scout` have no scored model runs yet (`CHANGELOG.md`, 0.4.1 and 0.4.2).
- Jack never pushes, never merges the integration branch into another branch unless the request covers it, and never does a real stop (money, messages, publishing, permanent deletes, account or permission changes, secrets).
- Tests: `evals/` (cases for `claude plugin eval`) and `tests/` (shell trials and the scorer). See `tests/README.md` for what they prove and what they do not.

## Where the ideas came from

Jack's wording is its own; these systems supplied the ideas. Thanks to their authors.

- **Matt Pocock skills** (mattpocock/skills): interview rounds over a design tree and its frontier; throwaway prototypes; tracer-bullet tickets with blocking edges; test first at agreed interfaces; the two-axis review (standards and spec); parallel implementers on one integration branch; the retro and its ladder.
- **BMAD Method** (bmad-code-org/BMAD-METHOD): frozen intent; investigate before asking; status values that route a fresh session; an unattended build that asks nothing and halts as blocked; review findings routed as intent gap, bad plan, patch or defer; the "next" rule; agent mistakes recorded as pitfalls.
- **Get Shit Done** (gsd-build/get-shit-done): claims tagged verified, cited or assumed; locked, discretionary and deferred decisions; a state file read first; a handoff on pause; worktrees merged behind a build-and-test gate.
- **Superpowers**: the hard gate before building; the builder check; the rulings ledger; no production code without a failing test; no completion claim without fresh evidence; a review per task plus one whole-change review; reviewers list what they declined to judge; a ticket ticked only on a passing check.
- **Spec Kit** (github/spec-kit): the converge step that compares the result to the intent and adds tickets for the gaps; standing principles every stage respects.
- **Hook skills**, for `hooker`: hwells4/create-hooks (a spec block with red and green cases, the lowest-rung ladder, a fixture-driven test runner, the speed budget); the author's own create-hook skill (base rate first, the way out, a log without content, live proof); kochetkov-ma/claude-brewcode's hook-creator (failure policy by kind, the Stop loop check); wayne930242/Reflexive-Claude-Code's writing-hooks (read the spec first, see it fail without the hook); anthropics/claude-plugins-official's hook-development (the lesson that an embedded reference goes stale).
- **Skill-authoring skills**, for `skilly`: SkillForge (the gate order, the REFUTE review, the doctor's checks); the author's own harness-authoring (the four-question need gate, the three greps and ten red flags); Anthropic's skill-creator (loading levels, the trigger loop, called where installed); skillify (create, adapt, update and test modes, buckets, licence gate, attribution, propagation, semver, the dry run); writing-skills from superpowers (a failing test first, the excuses table, form matched to failure). Commits and licences: `skills/skilly/references/attribution.md`.
- **claude-mem** (thedotmack/claude-mem): docs before planning, with sourced fact reports; the Do not list; memory across sessions.
- **Agent-Reach** (Panniantong/Agent-Reach, MIT), for `research`: the channel commands and the recipes the research skill was made from.

## Homes

On a first run in a project Jack writes `.jack/homes.md`: one line per kind of output and where it goes. It uses a home the project already has and creates each missing one (`decisions/log.md`, `GLOSSARY.md`, `outputs/`, `.jack/backlog.md`). Run folders live in `.jack/<feature>/`, are listed in `.jack/INDEX.md`, stay local (`.jack/` is added to `.gitignore`) and are never deleted.

The debugging method draws on Superpowers' systematic debugging; the map path and the glossary and decision notes draw on Matt Pocock's wayfinder and domain modeling skills. All of it is rewritten in Jack's own words.

## FAQ

**What is Jack for Claude Code?**
Jack is a free Claude Code plugin of fifteen skills. Give it one line and it plans the work, builds it test first, checks it with fresh evidence and writes down what it decided. The result is a folder in your project you can read and hand to a client.

**How do I install the Jack plugin for Claude Code?**
Run `/plugin install jack --marketplace deserteaglemj/jack` inside Claude Code, then type `jack: ` followed by your task.

**Is Jack free, and does it need an account?**
Jack is free under the MIT licence and needs no account or login. A plugin is plain files copied to your disk, so there is nothing to sign in to.

**Should I use Jack or BMAD, Superpowers, Get Shit Done or Spec Kit?**
If one of them already fits how you work, keep using it. Jack takes ideas from all of them and puts them in one plugin with one run folder. It makes no claim to be better than any of them.

**Does Jack send my code or data anywhere?**
Jack adds no server of its own, and its hooks run local Python. Two optional features reach out: when you ask `scout` to pick a skill and `ANTHROPIC_API_KEY` is set, it sends the Claude API your need, a line of context, and for up to 10 candidate skills the name, the first 300 characters of the description and a short excerpt of the skill text, which can include your own private skills (turn it off with `JACK_SCOUT_JUDGE=off`), and `research` looks things up on the web. Claude Code itself talks to Anthropic as it always does.

## Licence

MIT. See `LICENSE`, and `NOTICE.md` for third-party licences. Made by Marquis Jackson.

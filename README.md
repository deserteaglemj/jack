<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.png">
    <img src="docs/assets/banner-dark.png" alt="Jack: one line in, shipped, proven work out. /plugin install jack --marketplace deserteaglemj/jack" width="100%">
  </picture>
</p>

**One line in. Shipped, proven work out.** A Claude Code plugin that plans the work, builds it test first, checks it with fresh evidence, and writes down what it decided.

[![MIT licence](https://img.shields.io/badge/licence-MIT-d7263d)](LICENSE)
![Version 0.5.0](https://img.shields.io/badge/version-0.5.1-d7263d)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d7263d)
[![Evals: 8 of 10 measures meet target](https://img.shields.io/badge/evals-8%20of%2010%20measures-d7263d)](#proof)

Jack combines ideas from Matt Pocock's skills, BMAD Method, Get Shit Done, Superpowers and Spec Kit in one plugin, and [credits each of them](docs/credits.md).

## Install

```
/plugin install jack --marketplace deserteaglemj/jack
```

Then type a task:

```
jack: add CSV export to the invoices page
```

Jack runs unattended and reports at the end. Want questions first? Type `jack, interview me about the invoice export`. MIT licensed, no account.

Release notes and new skills by email: [quis.space/jack](https://quis.space/jack). Optional.

## What a run leaves behind

Every run writes a folder you can read, hand to a client, or resume in a fresh session. A sample is in [`examples/order-export/`](examples/order-export/).

```
.jack/order-export/
├── state.md       where the run is; read first on resume
├── intent.md      goal, done means, what is locked, what is left out
├── research.md    findings with sources, approaches, the pick
├── facts.md       claims tagged verified, cited or assumed; a Do not list
├── issues/        one small ticket per file, with pass criteria
├── rulings.md     every decision Jack made itself, with why
└── deferred.md    review findings left for later
```

## What you get

- **A run folder you can read.** Every run writes `.jack/<feature>/` with `intent.md`, `facts.md`, `rulings.md` and `summary.md`, and a `state.md` a fresh session reads first to pick the run back up.
- **Questions only if you want them.** The default path asks nothing: open decisions become entries in `rulings.md` and real stops become blocked tickets. The interview path ends in one short approval card.
- **Test first, then proof.** `build` writes the failing test before the code. `check` collects fresh evidence per ticket, scans for bad patterns and reviews each ticket and the whole change.
- **Facts before a plan.** `ground` writes `facts.md` with claims tagged verified, cited or assumed, and a Do not list. `research` runs before every intent.
- **Hard limits.** Jack never pushes, never merges into another branch unless you ask, and never does a real stop: money, messages, publishing, permanent deletes, account or permission changes, secrets.
- **Skills for your own tooling.** `hooker` for Claude Code hooks, `skilly` for skills, `scout` to pick the right skill, `offer` to audit or build an offer, `debug` to find a root cause, `tester` to build a check that can fail.

## Skills

| Skill | Job |
|---|---|
| `jack` | Entry. Picks the path, resumes a run, shows status. |
| `auto` | The unattended run: zero questions, decisions recorded as rulings. |
| `interview` | Research, question rounds, then one approval card. |
| `ground` | Reads the real sources and writes `facts.md`. |
| `tickets` | Small tracer-bullet tickets with checkable pass criteria. |
| `build` | Test first, one worktree per helper, merged behind a gate. |
| `check` | Fresh proof per ticket, reviews, then converge. |
| `look-back` | Pitfalls for the next run, a summary, decisions filed. |
| `debug` | Root cause, a test on the faulty function, then the fix. |
| `research` | Routes a lookup, link, video or deep report to one recipe. |
| `hooker` | Makes, changes or judges a Claude Code hook in seven checked steps. |
| `skilly` | Creates, adapts, updates or tests a skill behind hard gates. |
| `scout` | Finds the best installed skill for the job. |
| `tester` | Builds a test or check that can actually fail. |
| `offer` | Builds or audits an offer behind evidence gates. |
| `domain` | Finds the best domain names and every ending each can have (.com, .co and more), with prices. |

Full descriptions: [docs/skills.md](docs/skills.md). How a run moves through them: [docs/how-a-run-works.md](docs/how-a-run-works.md).

## Proof

Everything below comes from files in this repo. Rerunning the full suite costs about $12 in model calls (`tests/README.md`, "Time and cost").

- **23 cases, 59 of 69 graded runs passed.** Sum of the per-case results in `tests/results/score.json`, scored 2026-11-28 (cases m01 to m17 and t03 to t10).
- **8 of 10 measures meet their target.** A measure meets its target when every case in it passed at least 2 of 3 runs (`tests/README.md`, "Score").
- **2 measures are below target, and they are listed here.** "Checks while building": the `debug` trial passed 0 of 3. "Runs without you": the real-stop case passed 1 of 3 (`tests/results/score.json`).
- **21 eval cases** sit in `evals/`; 16 of them and the trials are scored so far (`tests/README.md`).
- **111 self-test cases** cover `scripts/skilly_check.py` (`tests/README.md`, trial t13).

`tests/README.md` also lists what the tests do not prove: memory across sessions, a real dead helper, a real codebase, any model but Sonnet, and Jack against no plugin.

## Limits

- Mostly rules the agent follows, not code that enforces them. The two hooks add reminder lines; the one thing they block is a turn that ends mid-run, which the stage hook refuses once (`JACK_STAGE_HOOK=off` and `JACK_SCOUT=off` switch them off).
- Version 0.5.1. It is young, and the two below-target measures above are real.
- Tested with Sonnet on small fixtures, not on a large real codebase (`tests/README.md`).
- Memory across sessions is only as good as claude-mem's saving. Without it, memory is the run folders and `.jack/pitfalls.md`.
- Optional tools (plan page, failure board, claude-mem, ponytail-review, subagents) are used when present. `skills/jack/references/when-present.md` says what changes without each.
- `research` expects command-line tools listed in its Prerequisites (`skills/research/SKILL.md`).
- `offer` and `scout` have no scored model runs yet (`CHANGELOG.md`, 0.4.1 and 0.4.2).
- Jack never pushes, never merges the integration branch into another branch unless the request covers it, and never does a real stop (money, messages, publishing, permanent deletes, account or permission changes, secrets).
- Tests: `evals/` (cases for `claude plugin eval`) and `tests/` (shell trials and the scorer). See `tests/README.md` for what they prove and what they do not.

The full list, with what each script does and what data leaves your machine: [docs/limits.md](docs/limits.md).

## Combined from

Jack's wording is its own. These systems supplied the ideas, and Jack would not exist without them. Thanks to their authors.

- [Matt Pocock's skills](https://github.com/mattpocock/skills): interview rounds, tracer-bullet tickets, the two-axis review.
- [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD): frozen intent, the unattended build that halts as blocked.
- [Get Shit Done](https://github.com/gsd-build/get-shit-done): tagged claims, a state file read first, the merge gate.
- [Superpowers](https://github.com/obra/superpowers): no code without a failing test, no claim without fresh evidence.
- [Spec Kit](https://github.com/github/spec-kit): the converge step and standing principles.
- [Agent-Reach](https://github.com/Panniantong/Agent-Reach), [claude-mem](https://github.com/thedotmack/claude-mem) and the hook and skill-authoring projects named in [docs/credits.md](docs/credits.md).

## FAQ

**What is Jack for Claude Code?**
Jack is a free Claude Code plugin of sixteen skills. Give it one line and it plans the work, builds it test first, checks it with fresh evidence and writes down what it decided. The result is a folder in your project you can read and hand to a client.

**How do I install the Jack plugin for Claude Code?**
Run `/plugin install jack --marketplace deserteaglemj/jack` inside Claude Code, then type `jack: ` followed by your task.

**Is Jack free, and does it need an account?**
Jack is free under the MIT licence and needs no account or login. A plugin is plain files copied to your disk, so there is nothing to sign in to.

**Should I use Jack or BMAD, Superpowers, Get Shit Done or Spec Kit?**
If one of them already fits how you work, keep using it. Jack takes ideas from all of them and puts them in one plugin with one run folder. It makes no claim to be better than any of them.

**Does Jack send my code or data anywhere?**
Jack adds no server of its own, and its hooks run local Python. Two optional features reach out: when you ask `scout` to pick a skill and `ANTHROPIC_API_KEY` is set, it sends the Claude API your need, a line of context, and for up to 10 candidate skills the name, the first 300 characters of the description and a short excerpt of the skill text, which can include your own private skills (turn it off with `JACK_SCOUT_JUDGE=off`), and `research` looks things up on the web. Claude Code itself talks to Anthropic as it always does.

## More

- [How a run works](docs/how-a-run-works.md)
- [The sixteen skills](docs/skills.md)
- [Limits](docs/limits.md)
- [Where the ideas came from](docs/credits.md)
- [Glossary](docs/GLOSSARY.md) and [decision log](docs/decisions/log.md)
- [Tests and what they prove](tests/README.md)
- [Brand assets](docs/assets/): logo, banner and social image
- [Changelog](CHANGELOG.md), [contributing](CONTRIBUTING.md), [security](SECURITY.md)

## Licence

MIT. See [LICENSE](LICENSE), and [NOTICE.md](NOTICE.md) for third-party licences. Made by Marquis Jackson.

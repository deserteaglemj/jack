---
name: jack
description: "Jack: takes any task from one line to shipped, proven work, unattended (intent, grounded facts, tickets, test-first build, checks, look-back). Use without being asked for any request to build, add, change, fix or ship something that takes more than a couple of edits, in any project, even when the request never says jack; whenever a request names jack, however small; when asked to be interviewed or grilled before a build; when a .jack run folder exists for the work; for a run's status; to debug a failure; or to check finished work. Not for questions, lookups or one-line edits."
---

# Jack

Jack takes one line from the owner to shipped, proven work. Each stage is its own skill in this plugin. This skill picks the path, then hands each stage to its skill.

**Plugin root:** `${CLAUDE_PLUGIN_ROOT}`. Every Jack file uses that name for this plugin's folder. Where a file you read by path shows the name unexpanded, it means the folder two levels above this file (the base directory this skill loaded from, without `/skills/jack`).

**Shared reference**, in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/`. Read a file in full when a step names it:

- `run-folder.md`: the run folder, first run in a project, homes, the run index, `state.md`, principles, status values, frontier, resume, pause, commits.
- `templates.md`: the layout of every run file.
- `templates-project.md`: the layout of the project-wide files (`homes.md`, `INDEX.md`, `pitfalls.md`) and of decision log, glossary and backlog entries.
- `research-step.md`: the research every mode does before the intent, local and on the web every time, through the `research` skill, plus a search of the whole skill inventory for the skills that fit, written to `research.md`.
- `rulings-and-stops.md`: real stops, rulings, locked and discretionary decisions, when the owner is asked.
- `when-present.md`: the optional tools (skill inventory, plan page, run page, failure board, claude-mem, ponytail-review, subagents and a failed helper, calendar, pages, security review, Context Mode, shell, web) and what to do without them.

**Stage skills** live at `${CLAUDE_PLUGIN_ROOT}/skills/<stage>/SKILL.md` (`auto`, `interview`, `ground`, `tickets`, `build`, `check`, `look-back`, and `debug`, which check and build call on a repeated failure). `research` (`skills/research/SKILL.md`) is not a stage: the research step loads it, and it also works alone for any lookup. When the path reaches a stage, read that file in full and follow it. Do not read a stage before you reach it.

## 1. Pick the path

Take the first row that fits the request:

| The request | Path |
|---|---|
| "status", "where are we", "what's left" on a run | Status |
| check, review or verify work that is already built | Check alone |
| "debug this", "why does X fail", a failing test or command to fix | Debug |
| a `.jack/*/state.md` for this work has `Run: active` or `Run: paused`, or a run folder for this work has a missing or damaged `state.md` | Resume |
| the destination is unclear, or the work will not fit in about nine tickets | Map |
| The owner asks to be interviewed, grilled or asked first | Interview |
| fits one session and has no open decision | Size gate |
| anything else | Auto |

"Fits one session and has no open decision" means one thin slice (a single ticket's worth of work), and the request plus the project's files answer every choice that would change what gets built. When unsure, take Auto.

Done when you have told the owner the path in one line, for example "Jack: auto run, `.jack/invoice-export/`".

## 2. First run in a project

On every path except Status and Check alone: if `<project>/.jack/homes.md` is missing, follow "First run in a project" in `run-folder.md` before the path's first step.

Done when `.jack/homes.md` exists and each home path it names exists, or the path is Status or Check alone.

## 3. Run the path

### Status

Read every `.jack/*/state.md` in the project. For each run, print its title, Mode, Stage, Run and Next, then a ticket table built fresh from the ticket files' `Status:` lines, with each blocked ticket's `Waiting on:`. Write nothing. With no run folder, say "No Jack run in this project."

Done when the table is printed and no file changed.

### Check alone

Read and follow the check skill in its "Used alone" form.

Done when its report is sent.

### Debug

Read and follow `${CLAUDE_PLUGIN_ROOT}/skills/debug/SKILL.md` in its "Used alone" form. A failure inside an active run's ticket is debugged inside that run instead.

Done when its last "Done when" holds and its report is sent.

### Resume

Follow "Resume" in `run-folder.md`. Then continue at the `Stage:` in `state.md` and carry on through every later stage to stage 6, in the run's `Mode:`: auto runs continue inside the auto skill, interview and size-gate runs continue in the table below.

Done when the run reaches `Run: finished`, or `Run: paused` with a Handoff written.

### Map

Take the Interview path below when the owner asked to be interviewed, otherwise the Auto path (`Mode:` says which). Either way the interview skill's Map section runs right after the research step: decision tickets settled one at a time, then the map collapses into the intent and the stages run as usual. Nothing is built while a decision ticket is open.

Done when the path it took is done.

### Interview

| Stage | Skill | Done when |
|---|---|---|
| 1 | `interview` | `intent.md` ends in `Approved: <date> by the owner` (or `... by the owner (last round)`) |
| 2 | `ground` | `facts.md` exists, every claim is tagged, every code map path exists |
| 3 | `tickets` | every ticket file is complete and `state.md` shows `Tickets approved: <date> by the owner (one approval)` (or `(last round)`) |
| 4 | `build` | every ticket is `done` or `blocked` |
| 5 | `check` (whole change) | the whole-change review has no open finding and every Done means line passes or is reported |
| 6 | `look-back` | `summary.md` exists and lessons are recorded or "none qualified" |

The owner answers the interview's question rounds, then approves once, on the interview's short approval card, or by his yes to the last round when it leaves nothing open (interview step 7). That one approval covers the intent and the ticket list. After it, ask him nothing.

Done when stage 6 is done and your last message is the Final report from `templates.md`.

### Size gate

1. Make the run folder (`Mode: size-gate`) by "New run" in `run-folder.md`. Follow `research-step.md` and write `research.md`; its pick is a ruling, challenged first when costly to undo ("Pick challenge" in `rulings-and-stops.md`). Then write the three-line `intent.md` from `templates.md`, ending `Approved: <date> size gate`. Done when `research.md` exists before `intent.md`.
2. Run `ground`. An open decision it turns up becomes a ruling (`rulings-and-stops.md`); the intent stays frozen. If ground shows the work needs more than one ticket, write them with the tickets skill in auto mode instead of step 3's single ticket.
3. Write the one ticket as `issues/01-<slug>.md` in the tickets template, its `**Skills:**` line from `research.md`, set `Tickets approved: <date> size gate`, then run `build`, `check` and `look-back`.

Asks the owner nothing. Done when stage 6 of the table above is done and the Final report from `templates.md` is sent.

### Auto

Read and follow `${CLAUDE_PLUGIN_ROOT}/skills/auto/SKILL.md`.

Done when its final report is sent.

## Rules for every path

- **Hard gate.** Nothing is built (no code, no deliverable file) until `intent.md` ends in an `Approved:` line and `state.md` shows `Tickets approved:`. Writing run files is not building.
- **Frozen intent.** Once approved, `intent.md` is read-only to you. Only the owner changes it. Work that shows the intent is wrong is an intent gap: that ticket goes `blocked`, `Waiting on: the owner`, and the run goes on.
- **Principles first.** Read the project's principles (`run-folder.md`) before each stage's first step.
- **Investigate before asking.** Facts come from files, git, docs and tools. The owner is asked only for decisions, and only where `rulings-and-stops.md` allows.
- **Rulings ledger.** Every decision you make yourself and every deviation from a ticket goes in `rulings.md` the moment you make it.
- **Real stops are the owner's.** Never ruled on, never done: `rulings-and-stops.md`.
- **Proof before done.** No ticket or run is called done without fresh proof from the check skill.
- **State is current.** `state.md` is updated after every stage change and ticket status change.
- **Fixed homes, kept plans.** Every output goes to its line in `.jack/homes.md`, and no run file is ever deleted (`run-folder.md`, Homes and the run folder rules).
- **A stage is its skill file.** Running a stage means reading that stage's SKILL.md in full first, then doing each of its steps. A stage done from memory, or "kept short", is a skipped stage.
- **Every stage hands off.** A finished stage goes straight on to the next one in the same turn, and so does a turn that starts with the owner's answer or approval: "Next stage" in `run-folder.md`. This holds for a stage skill typed by itself too.
- **No stage is optional.** A small or resumed run still does ground, the whole-change review and look-back; it does each one briefly. Size or cost is never a reason to skip a stage or to offer it for later.
- **Finish, then report.** Outside the Interview path's question rounds and its one approval, never stop to ask and never end on a question or an offer ("say the word and I will..."). Carry the run to `Run: finished`, or to every remaining ticket `blocked`, or to a Pause (`run-folder.md`) when the session must end, and send the Final report from `templates.md` in its literal layout.
- **Work that never said jack.** Jack starts by itself on a request to build, add, change, fix or ship something that takes more than a couple of edits; the paths above apply unchanged, and line one of the reply names the path. A question, a lookup, or a change of one or two edits that did not name jack is not a run: do it directly.
- **A request to do work that names jack always gets a run folder**, even for a tiny task: take the Size gate, never do the work outside a run. (Status and Check alone are not work requests and make none. Debug makes none either: its log, `Red:`, `Proof:` and pitfall are its record.)

# Run folder

Every Jack run keeps its files in `<project>/.jack/<feature-slug>/`.

- `<project>` is the top folder of the main checkout (`git worktree list`, first line), or the current folder outside git. The run folder stays there even when code is built in a worktree, so any session finds it.
- `<feature-slug>` is two to four lowercase words joined by hyphens, named for the outcome.
- The folder is the run's memory: a fresh session needs nothing else.
- **Plans are kept.** Run folders stay local and ignored by git (`.jack/` is in `.gitignore`, from "First run in a project"), so what they hold needs no care. No stage deletes, empties or moves a run file or a run folder, during the run or after it. Every run has one line in `.jack/INDEX.md` (slug, title, dates, mode, outcome, path) from the moment its folder is made, updated when it pauses and when it finishes.

| File | Written by | Holds |
|---|---|---|
| `state.md` | every stage | stage, mode, what is next, the ticket table. The first file a resuming session reads |
| `research.md` | interview, auto or size gate, before the intent | unknowns, findings with sources and dates, prior art, the skills that fit, approaches, the pick |
| `intent.md` | interview or auto | goal, done means, decisions, not now. Frozen once approved |
| `map.md`, `decisions/<NN>-<slug>.md` | interview's Map section (Map path only) | the destination and one decision ticket per open question |
| `page.html` | `scripts/jack_page.py` | the run page, redrawn after every status change |
| `facts.md` | ground | tagged claims, code map, Do not |
| `issues/<NN>-<slug>.md` | tickets | one ticket per file |
| `rulings.md` | any stage | every decision the agent made itself |
| `deferred.md` | check | findings left for later |
| `base.txt` | build | the commit the run starts from |
| `summary.md` | look-back | the run's end report |

Project-wide, in `<project>/.jack/`:

- `homes.md`: where each kind of output lives in this project. Written once by "First run in a project"; read by every stage.
- `INDEX.md`: one line per run, old and new.
- `pitfalls.md`: written by look-back and debug; read by ground and build on every later run.
- `principles.md` (optional, written by the owner): standing rules for this project.

Layouts: `templates.md` beside this file for run files, `templates-project.md` for the project-wide files.

## First run in a project

Runs before anything else on every path except Status and Check alone (those write no run files), whenever `<project>/.jack/homes.md` is missing. Creating homes is setup, not building: the hard gate does not hold it back.

1. **Jack's own files.** Make `<project>/.jack/`. Write `INDEX.md` and `pitfalls.md` from `templates-project.md` if either is missing.
   Done when `.jack/INDEX.md` and `.jack/pitfalls.md` exist.
2. **Find or make each home.** For each kind below, take the first that fits: a path the principles name for that kind; else the first "look for" path that exists; else create the standard path, with its heading from `templates-project.md`.
   - Decision log: look for `decisions/log.md`, `docs/adr/`, `DECISIONS.md`; standard `decisions/log.md`.
   - Glossary: look for `GLOSSARY.md`, `docs/glossary.md`; standard `GLOSSARY.md`.
   - Pages (report pages for a person): look for `outputs/`; standard `outputs/`. Also copy the rule the principles give for report pages (look, index command), with its source, or write none.
   - Backlog (undated follow-ups): look for `TODO.md`, `BACKLOG.md`, `.jack/backlog.md`; standard `.jack/backlog.md`.
   Done when every kind has a path that exists now, and you know for each whether it was found or created.
3. **Ignore `.jack/`.** Inside git (`git rev-parse --is-inside-work-tree` prints `true`): when `git check-ignore -q --no-index .jack/INDEX.md` fails, add the line `.jack/` to `<project>/.gitignore`, creating the file if needed. Leave the edit uncommitted. Files under `.jack/` that git already tracks (`git ls-files .jack`) stay as they are; note their count. Outside git, skip this step.
   Done when `git check-ignore -q --no-index .jack/INDEX.md` succeeds, or the project is not a git repo.
4. **Write `homes.md`** from `templates-project.md`: one line per kind with its path and found or created, the pages rule, and the gitignore result (added, already there, or "skipped: not a git repo").
   Done when each home line (Runs, Pitfalls, Decision log, Glossary, Pages, Backlog) names a path that exists.

## Homes

Every output of a run goes to the path on its line in `.jack/homes.md`: decision log entries, glossary terms, report pages, backlog items, pitfalls. No stage picks a home itself. A home whose path is gone is created again at that same path. To move a home, the owner edits its line.

## New run

Make `<project>/.jack/<feature-slug>/` and its `state.md` (`templates.md`), then add the run's line to `.jack/INDEX.md` with outcome `active`. Done when the folder, `state.md` and the index line exist.

## Principles

A project's **principles** are its `CLAUDE.md` and `AGENTS.md` at the top folder (whichever exist) plus `.jack/principles.md` when present. Every stage reads them before its first step. A step that would break a principle does not run: its ticket becomes `blocked` with `Waiting on: the owner` naming the principle.

## Status values

**Stage** (in `state.md`), in order: `interview`, `ground`, `tickets`, `build`, `check`, `look-back`, `finished`. A stage is over when its skill's last "Done when" holds; then `Stage:` moves to the next value.

**Run**: `active`, `paused` (a Handoff is written), `finished`.

**Ticket status**: `ready`, `in-progress`, `done`, `blocked`.
- `blocked` adds `Waiting on: <who or what>`: `the owner` for a real stop, an intent gap or a broken principle; otherwise the exact error or failing output.
- `done` adds `Proof: <the check and its result>`.

The **frontier** is every `ready` ticket whose `Blocked by` tickets are all `done`. The **next** ticket is the lowest-numbered one on the frontier.

## Next stage

A stage skill that reaches its last "Done when" has finished one stage, never the work. This holds whether the owner typed that skill by itself (`/jack:interview`, `/jack:ground`, `/jack:tickets`, `/jack:build`) or the jack or auto skill reached it. In the same turn, before any report:

1. Find the next stage: the first one in this order whose output the run folder lacks. interview (`intent.md` ends in `Approved:`), ground (`facts.md`), tickets (`state.md` shows `Tickets approved:`), build (every ticket `done` or `blocked`), check (Converge lists every Done means line), look-back (`summary.md`). Inside a run that started at the interview this is simply the next value of `Stage:`. A stage typed alone that skipped an earlier one goes back for it first, so the hard gate holds.
2. Set `Stage:` and `Next:` in `state.md` to that stage, read its `skills/<stage>/SKILL.md` in this plugin in full, and follow it.
3. Repeat until look-back's last "Done when" holds, then send the Final report (`templates.md`).

- **A reply from the owner carries the run on, it does not end it.** When he answers a round or gives his one approval, that same turn goes on from the step that was waiting and through the stages after it. A turn that ends on "approved", a recap or an offer to continue has dropped the run.
- **The run waits for the owner in the interview only**, and only in interview mode: for its question rounds, then for one approval on the approval card (or for none, when the last round's yes is the approval: next line). Nothing after that approval waits for him, the ticket list included. Anywhere else, a turn that ends before the Final report is a skipped stage, unless the session must stop (Pause below).
- **The last round's yes can be the approval.** When his "yes" to the last question round leaves nothing under Decide now, no "needs your answer" line and no line under Stops for the owner in `intent.md`, that yes is the approval: show the card for reading only, add `Approved: <date> by the owner (last round)`, and start ground in the same turn; a yes that carries a change, an open decision, a "needs your answer" line or a stop for the owner still waits on the card.
- **A later message in a session with an active run** (`Run: active` in a `.jack/*/state.md` for this work) is read as part of that run: go on at `Stage:`, unless the owner says to stop or asks for something else.
- **A path that is driving wins on how.** When the jack skill's Size gate or the auto skill is running the stages, its steps say how each one is done (the size gate writes its one ticket itself; auto asks nothing). A stage skill's closing "Next stage" line then means: return to the driver's next step. The driver sends the one Final report. This rule adds only that no turn ends between its steps.
- **Say where the run is.** Every reply during a run, and the reply that follows a finished stage, ends with one stage line: `Jack: done <stages>; now <stage>; left <stages>`. The Final report is the one exception: its layout stands as written.
- The check skill used alone on work with no run, the debug skill used alone, and look-back used alone have no next stage: their report is the end, and its last line names the Jack skill that fits what is left when one does (check alone that found defects names `jack` to fix them; debug alone that ended in its Stop names the interview), or says none.

## Hook

The plugin's hook (`scripts/jack_stage_hook.py`, registered in `hooks/hooks.json`) reads every `.jack/*/state.md` in the project.

- **At session start** (startup, resume, clear, compaction, fork) it lists each `active` or `paused` run: title, slug, `Mode:`, `Stage:`, `Next:` and a pointer to the stage skill. The list is project data: a run on it may belong to another session, so go on with one only when it is this session's work or the owner asks.
- **On each prompt** it adds one line per `active` run that this session is working. It decides that from the session's own transcript: the session whose tool call naming the run folder is stamped at the moment `state.md` was last modified (from 60 s before to 5 s after) is the one that wrote it last. Reading or citing another run earns no line, unless that tool call happens to land in the same minute as the owner's write. With no readable transcript every active run gets its line.
- Both list the stages done, the stage now and the stages left (the session-start list when the runs it shows share one stage).
- **When a turn ends** (Stop) it refuses the stop once, naming the run, its `Stage:` and `Next:` line and saying to go on, or to write a Pause or a blocked ticket if the run truly cannot go on. It does so only when this session last wrote the run's `state.md`, the run is `active`, nothing is in the background or scheduled, the stop was not refused already, and the last message is not a Final report. At ground to look-back nothing waits on the owner, so whatever the message ends on, it refuses when the ticket table leaves stages: some ticket ready or in progress, or every row done; no rows counts only at ground and tickets (at build, check and look-back a table it cannot read lets the stop through), and every open ticket blocked lets it through. In the interview it refuses only when the message's last line is the stage line naming the interview and the message is not a question round, an approval card or a question with a `**Next:**` line for the owner. The refusal also says: if the owner's last message asked for something else or said to stop, end the turn again and it passes. Any doubt lets the stop through.
- It shows at most three runs and writes nothing; only the Stop refusal above blocks. `JACK_STAGE_HOOK=off` in the environment silences all three. Its spec card and cases are in `tests/hooker/`.

The per-prompt line follows `state.md`, so the rule under "state.md" below matters twice: the session is reminded only while it is the one that last wrote that file, in a tool call that spells out the run folder (`.jack/<slug>/...`). A session that leaves the writing to a helper, or writes through a relative path after a `cd`, gets no line. The skills work without the hook.

## state.md

Update it after every stage change and every ticket status change, then redraw the run page ("Run page" in `when-present.md`). Its `Next:` line always names one concrete action ("build ticket 03", "run check on the whole change"), never "continue". Done when `state.md` matches the ticket files and its `Page:` line names the redrawn page (or says no shell).

## Resume

**A damaged run first.** `intent.md` missing in a run folder that has ticket files: the run cannot know what was approved. Set every ticket that is not `done` to `blocked` with `Waiting on: the owner: intent.md is missing; approve the intent again`, write that in the Final report, and stop the run there. `state.md` missing, empty, or unreadable (no `Stage:` or `Mode:` line, or a table that cannot be read): rebuild it before step 1, from files only:

- title and approval from `intent.md` (its `# Intent:` heading and `Approved:` line); `Mode:` from that line (`by the owner` is interview, `auto` is auto, `size gate` is size-gate);
- the ticket table from every `issues/*.md` file: number, title, `Blocked by:` and `Status:` exactly as each file states them. Never write a status a ticket file does not state: a file with no readable `Status:` line goes in as `unreadable`, is never on the frontier, and is named in the ruling and under Blocked in the Final report;
- `Tickets approved: rebuilt <date>` when the mode is auto or size-gate, or any ticket file shows `in-progress`, `done` or `blocked` (building had started, so the gate had been passed); otherwise `no`, and the run goes on at the tickets stage, which asks nothing;
- the integration branch and worktree from `git worktree list` (a `jack/<slug>` branch), else `none`; `base.txt` gives the base commit when it exists;
- `Stage:` from which files exist, newest first by file time: `look-back` if `summary.md` exists, else `check` if every ticket is `done` or `blocked`, else `build` if tickets are approved, else `tickets` if `facts.md` exists, else `ground` if `intent.md` is approved, else `interview`;
- `Run: active`, and `Next:` from the rule in "state.md" above.

Record the rebuild as a ruling: `R<n>: state.md rebuilt from the ticket files`, naming what was missing and each file it read. Done when `state.md` exists with every field above and its table matches the ticket files line for line.

1. Read `state.md`, then `intent.md`, then the `Status:` line of every ticket file. The ticket files win over the table: fix the table to match.
2. A ticket found `in-progress` goes back to `ready`: its session ended. Its uncommitted changes stay in the worktree; the rebuild reads them as a starting point and trusts none of them without proof.
3. Never redo a `done` ticket. The one exception is a red build after a merge (the build skill).
4. Continue at `Stage:` in the run's `Mode:`.

Done when the table matches the ticket files and `Next:` names the action you are taking.

## Pause

When a session must stop before the run is finished: set `Run: paused`, write the Handoff section of `state.md` (what was in flight, what was tried and failed, the exact next command), and set the run's outcome in `.jack/INDEX.md` to `paused` with today's date. Done when a fresh session could take the next step from `state.md` alone and the index line says `paused`.

## Commits

- Named paths only: `git add <paths>`, then `git commit -m "..." -- <paths>`. Never commit what another session staged.
- Never push. Never merge the integration branch into another branch unless the owner's request covers that.
- Never `--no-verify`. A hook that refuses a commit is a failing check, not an obstacle.

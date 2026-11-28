---
name: tickets
description: "Jack stage 3: slices the approved intent into small tracer-bullet tickets, one file each, with blockers, a status line, where it is tested (or how it is proved, for work that is not code) and checkable pass criteria. Type /jack:tickets, or reach it through jack."
disable-model-invocation: true
---

# Tickets

Goal: work that any fresh session can pick up cold.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md`, `rulings-and-stops.md` and the ticket part of `templates.md` before step 1.

**Mode** comes from `state.md`. No mode asks the owner anything here: in interview mode his one approval (the interview's approval card, or his yes to the last round when nothing was open) already covers the ticket list. **Used alone**: the source is the spec or intent the request names, the tickets go to `.jack/<slug>/issues/` (a run folder made by "New run" in `run-folder.md`, after "First run in a project" if `.jack/homes.md` is missing), and the mode is interview.

## Slicing rules

- **Tracer bullets.** Each ticket is a thin vertical slice: a narrow but complete path through every layer it needs (data, logic, interface, tests), never one layer on its own. A finished ticket can be shown or checked by itself.
- **Fits one fresh session.** A ticket a new session cannot finish from its file plus `intent.md` and `facts.md` is too big: split it.
- **Prefactor first.** If a small reshaping of existing code makes the work easy, that is ticket 01. Make the change easy, then make the easy change.
- **Wide refactor.** One mechanical change that breaks many call sites at once (a rename, a retyped shared symbol) is the exception to vertical slices. Sequence it as expand, migrate, contract: add the new form beside the old; move call sites over in batches, one ticket each, blocked by the expand; then delete the old form in a ticket blocked by every batch.
- **Blocking edges.** Each ticket names only the tickets that truly gate it. Tickets with no blocker can run at the same time, so a false edge costs speed.
- **Real stops get their own ticket.** Every line under Stops for the owner in `intent.md` becomes a `blocked` ticket with `Waiting on: the owner: <action>`, blocked by the work before it (`rulings-and-stops.md`).
- **Facts, not paths.** A ticket points at the `facts.md` lines it relies on instead of copying paths or code that go stale. The one exception is a decision a prototype settled more exactly than prose can (a state model, a schema): inline the smallest part, marked as from the prototype.

## Pass criteria

Each criterion is a check someone can run, with the result that passes.

- **Built by jack:tester.** Before writing the first pass criterion, load `jack:tester` ("Loading a chosen skill" in `when-present.md`; when the Skill tool refuses, read `${CLAUDE_PLUGIN_ROOT}/skills/tester/SKILL.md` by path) and follow its steps 1 to 5: each criterion names the wrong result it catches, goes through the `Tested at:` or `Proved by:` interface, and says where its input and expected value come from.
- **Code:** the `Tested at:` line names the public interface the tests go through. Criteria are behaviours seen through that interface ("export of 3 invoices returns a 3-row CSV").
- **Not code** (writing, research, operations): replace `Tested at:` with `Proved by:` and name proof a reader can run: a link that opens, a count that matches its source, a file read back, a section present, a reviewer pass against a stated rubric.
- An `[assumed]` fact the ticket depends on is its first criterion.

## Steps

1. **Draft.** From `intent.md`, `facts.md` and the principles, draft the slices. Number them from 01 in dependency order, blockers first.
   Done when every Done means line of `intent.md` is covered by at least one ticket's pass criteria.

2. **Write the files.** One file per ticket at `issues/<NN>-<slug>.md`, in the template, `Status: ready` (stop tickets `Status: blocked`). Build the ticket table in `state.md`. Then ask `jack:scout` once per ticket ("Skill inventory" in `when-present.md`): the need is the ticket's title and its What to build line, and the context is the intent's Goal (used alone: the spec's goal) and that ticket's pass criteria. Fill each ticket's `**Skills:**` line from scout's picks for it plus the `S<n>` lines of `research.md` that fit its work; a pick not yet in `research.md` is appended there as a new `S<n>` line first. A ticket no skill fits says `none`. Used alone with no `research.md`, write name, path and `build` or `check` on the line.
   Done when every file has all six parts: title, what to build, blocked by, status with facts, skills, and pass criteria under `Tested at:` or `Proved by:`, and Searches run in `research.md` names the scout call for each ticket or holds the no-scout-engine line.

3. **Review the list.** Re-read the tickets against the slicing rules: any horizontal slice, a ticket too big for one session, a false or missing blocking edge, a criterion no one could run. Fix each.
   Ask nothing, in every mode: the list is not shown to the owner for approval. Write `R<n>` in `rulings.md` for any slicing choice that would change what gets built.
   Done when the check finds nothing to fix.

4. **Record.** Set `Tickets approved:` and `Stage: build` in `state.md`. The value is `<date> by the owner (one approval)` when `intent.md` ends in `Approved: <date> by the owner`, `<date> by the owner (last round)` when it ends in `Approved: <date> by the owner (last round)`, `<date> auto` or `<date> size gate` in those modes, and `<date> self-checked` when this skill was used alone and no intent is approved yet. With the plan page present (`when-present.md`), add one step per ticket.
   Done when `state.md` shows the approval line and its table matches the ticket files.

Then follow "Next stage" in `run-folder.md` in the same turn: with an approved `intent.md` that means reading `${CLAUDE_PLUGIN_ROOT}/skills/build/SKILL.md` in full and going on; used alone without one, the rule sends you back for the intent first. The end of this stage is not a place to stop, report or ask.

Done when every ticket file has all six parts, every stop has its own blocked ticket, and `state.md` shows `Tickets approved:`.

---
name: build
description: "Jack stage 4: builds every ticket on the frontier without asking anything, test first, one helper per ticket in its own git worktree when several are ready, merged onto one integration branch behind a build-and-test gate. A stuck ticket halts as blocked and the run moves on. Type /jack:build, or reach it through jack."
disable-model-invocation: true
---

# Build

Goal: every ticket built, with no question to the owner.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md` (frontier, commits), `rulings-and-stops.md` and `when-present.md` before step 1. The check skill is `${CLAUDE_PLUGIN_ROOT}/skills/check/SKILL.md`.

**Used alone**: the tickets are the run folder's `issues/`, or the ones the request names. With no tickets or no approved intent, build nothing yet: go back for the missing stage by "Next stage" in `run-folder.md`, then return here. Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

## The laws

- **Hard gate.** Build nothing unless `intent.md` ends in an `Approved:` line and `state.md` shows `Tickets approved:`. If either is missing, build nothing and go back for the missing stage by "Next stage" in `run-folder.md`.
- **No production code without a failing test first.** For code, write one test at the ticket's `Tested at:` interface, run it, and see it fail for the right reason. Write `Red: <command> failed with <message>` in the ticket. Then write only the code that makes it pass. One test, one small piece of code, repeat: never all the tests first. A test asserts values from an independent source (a worked example, the spec), never a recomputation of what the code does.
- **Not code:** the same order. Write down the proof check first and run it against the empty result (the file is missing, the count is wrong): that is the `Red:` line. Then do the work.
- **Tests by jack:tester.** Before writing the red test or the proof check, load `jack:tester` ("Loading a chosen skill" in `when-present.md`; when the Skill tool refuses, read `${CLAUDE_PLUGIN_ROOT}/skills/tester/SKILL.md` by path) and follow it, the wrong twin of its step 7 included. A ticket that must keep behaviour (a prefactor, a rename) takes its step 6 exception, recorded as a ruling.
- **Copy, do not invent.** Follow the patterns `facts.md` points at. A method that "should" exist and is not in `facts.md` is checked in the source before use.
- **Never guess past a block, and never change `intent.md`.**

## Before the first ticket (code)

1. In a git repo: write the current commit to `base.txt` (`git rev-parse HEAD`). Make the integration branch `jack/<slug>` in a worktree of its own: the session's worktree tool when it has one, otherwise `git worktree add ../<repo>-jack-<slug> -b jack/<slug>`. Write the branch and path to `state.md`. Outside git, or for work that is not code, skip worktrees and write `not code` or `no git` to `base.txt`.
   Done when `base.txt` holds a commit (or the reason there is none) and `state.md` names the branch and worktree.

## Steps

1. **Take the frontier.** Recompute it from the ticket files (`run-folder.md`). Read `.jack/pitfalls.md` and the Do not list in `facts.md`.
   - One ticket: build it here, by step 2.
   - Several: give each its own implementer subagent, running in the background, each in its own git worktree on its own branch `jack/<slug>-<NN>`, where it commits its ticket. This is not a judgment call: two or more ready code tickets always get one helper each, however small they look, and you never build them yourself in the integration worktree. Each helper branch reaches `jack/<slug>` only through the merge gate in step 3. Two writers never touch the same files: tickets whose code map lines share a file run one after the other. Brief each implementer with pointers, not copies: its ticket path (its `**Skills:**` line names the skills to load first), `intent.md`, `facts.md`, the principles, `.jack/pitfalls.md`, and "Follow step 2 of `<build SKILL.md path>` and the per-ticket part of `<check SKILL.md path>`. First command in your worktree: `git checkout -B jack/<slug>-<NN> jack/<slug>`. Commit on that branch with named paths. Ask nothing; a block is reported with its exact error."
   - No subagent tool: build the frontier one ticket at a time here.
   - An implementer that errors, times out, returns nothing, or reports without its ticket's `Proof:` or exact block follows "A failed helper" in `when-present.md`: one retry, then you build that ticket here by step 2, with its ruling. This is the one case where you build a ticket of a several-ticket frontier yourself.
   Done when every frontier ticket is being built and is `Status: in-progress`.

2. **Each ticket**, whoever builds it:
   1. Set `Status: in-progress`. Re-read `intent.md` and the ticket's `Facts:` lines. Check every `[assumed]` fact it depends on first. Load every skill on the ticket's `**Skills:**` line before the first line of work ("Loading a chosen skill" in `when-present.md`) and follow it where it covers the work; where it conflicts with the ticket or the laws above, the ticket and the laws win, recorded as a ruling.
   2. Build it by the laws above. A choice the ticket leaves open, or any step that departs from the ticket or `facts.md`, is a ruling: write `R<n>` in `rulings.md` now.
   3. A real stop met mid-ticket: stop that part, split it out as a blocked ticket (`rulings-and-stops.md`), and finish the rest.
   4. Run the per-ticket part of the check skill. It sets `done` with `Proof:`, or `blocked`.
   Done when the ticket is `done` with a `Proof:` line, plus a `Skills used:` line when its `**Skills:**` line names any, or `blocked` with a `Waiting on:` line.

3. **Merge gate.** When a helper finishes, you (the main session, never the helper) merge its branch onto `jack/<slug>` in the integration worktree with exactly `git merge --no-ff jack/<slug>-<NN>`, never by copying its files or rebuilding its change. Confirm the merge landed with `git log --merges --oneline -1` before going on. A helper that could not commit in its worktree is a failed helper (`when-present.md`): its ticket is rebuilt, never hand-copied. After the merge, run the project's build and full test command in the integration worktree. Green: remove the helper's worktree (`git worktree remove <path>`) and its branch. Red: the ticket that caused it goes back to `in-progress` and loses its `Proof:` line (the one case where a `done` ticket is worked again); run the debug skill (`${CLAUDE_PLUGIN_ROOT}/skills/debug/SKILL.md`) on the failing test, inside the run, on the integration branch, then run the gate again. If debug ends in its Stop, the ticket is `blocked` with debug's log. A merge conflict is fixed the same way, by the main session.
   Done when the integration branch is green after every merge.

4. **Blocked.** A ticket that cannot go on: `Status: blocked`, with `Waiting on:` holding the exact question, refusal or failing output. Leave it and take the next frontier ticket.
   Done when the reason is written in the ticket and in `state.md`.

5. **Repeat.** Recompute the frontier after every finished ticket and start the new frontier at step 1. Stop when the frontier is empty. Update `state.md`, the run page, and the plan page when present, as each ticket finishes.
   Done when every ticket is `done` or `blocked`.

Set `Stage: check` in `state.md`, then go straight on to the check skill's whole-change steps in the same turn ("Next stage" in `run-folder.md`). The end of building is not the end of the run and not a place to report or to ask whether to continue: a run that stops here, or offers the check and look-back for later, has broken "No stage is optional". Done when every ticket is `done` or `blocked`, the integration branch is green, and the blocked tickets with their `Waiting on:` lines are listed in one place in `state.md`.

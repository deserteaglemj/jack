---
name: check
description: "Jack stage 5: proves each ticket with fresh evidence before it is called done, scans for bad patterns, reviews each ticket and then the whole change on two axes (standards, and what was asked), routes every finding, and converges until each Done means line passes. Type /jack:check, or reach it through jack, also for work Jack did not plan."
disable-model-invocation: true
---

# Check

Goal: "done" means proven, on every ticket and on the whole change.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md` (commits) and `when-present.md` before step 1.

**No completion claim without fresh evidence.** A result counts only if you ran the check during this step and read its output. An earlier run, a subagent's word, or "it should pass" does not count.

**A reviewer that fails** (errors, times out, returns nothing, or leaves out its findings with quotes or its Declined to judge list) follows "A failed helper" in `when-present.md`: one retry naming the missing part, then you do that review yourself from the same brief, with its ruling.

## Used alone

For work Jack did not plan (typed as `/jack:check`, or "check this"): Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

- **Fixed point:** the commit, branch or tag the request names; otherwise `git merge-base HEAD <default branch>`; on the default branch itself, `HEAD` plus the uncommitted changes. Confirm it resolves (`git rev-parse`) and the diff is not empty before going on.
- **Spec:** the file the request names; otherwise a `.jack/*/intent.md` matching the work; otherwise part two reports "no spec available".
- Run step 7 on that diff and spec, then give every finding a verdict and a route as in step 8. Apply patches only when the request asks for fixes; otherwise report them as "patch, not applied".
- Report the two parts, every finding with its verdict and route, and both Declined to judge lists.

Done when the report is sent.

## Routing findings

Every finding from any review gets a **verdict** (real, or dismissed with the reason) and, when real, one **route**:

- **Intent gap:** the intent is wrong or silent where it matters. The ticket goes `blocked`, `Waiting on: the owner`, with the finding. The intent is not touched.
- **Bad plan:** the ticket itself was wrong, so the code does the wrong thing well. Revert that ticket's commits on the integration branch (`git revert`), rebuild it from its ticket file by the build skill, and add one to its `Loops:` line. At `Loops: 3` it goes `blocked` with the last failing output.
- **Patch:** a real defect inside the ticket's scope. Fix it now.
- **Defer:** real, outside this run's goal. Add a line to `deferred.md`.

## Per ticket, before `Status: done`

1. **Fresh proof.** Run each pass criterion now and read the result. Tick a box only on a pass. A code ticket needs a `Red:` line; without one, prove the test was red: set the source change aside (`git stash`), run the test, see it fail, restore (`git stash pop`), and write the `Red:` line. A test that passes without the change proves nothing: rewrite it (a ticket that must keep behaviour shows its failing twin instead, by jack:tester's step 6). Before writing or rewriting any check, here or in step 9, load `jack:tester` ("Loading a chosen skill" in `when-present.md`; when the Skill tool refuses, read `${CLAUDE_PLUGIN_ROOT}/skills/tester/SKILL.md` by path) and follow it.
   Done when every box is ticked on a result from this step, or a criterion failed.

2. **Bad-pattern scan.** Search the ticket's change for every item under Do not in `facts.md` and every pitfall in `.jack/pitfalls.md`.
   Done when each item was searched and none is present, or each hit is fixed.

3. **Ticket review.** Give a fresh reviewer subagent the ticket file, the ticket's diff (or, for work that is not code, the files it produced), the Do not list, the principles' paths, and the name and path of each skill on the ticket's `**Skills:**` line marked for check (in `research.md`, or on the line itself when there is no `research.md`), to load first. Brief: "Review this one ticket against its file and the principles. Return each finding with a quote of the line it concerns, and a list headed Declined to judge naming what you did not or could not assess." Route every finding. When the ticket's change touches logins, secrets, permissions or access, also follow "Security review" in `when-present.md` (the review, or the added brief line without one) and route its findings the same way.
   Done when every finding has a verdict and a route, the reviewer's Declined to judge list is copied into the ticket, and a change touching logins, secrets, permissions or access has its security review or the stated substitute.

4. **Commit** (in a git repo). For code, with ponytail-review present, run it on the uncommitted diff and fix its Must fix items. Then commit with named paths (`run-folder.md`). Outside git, skip this step.
   Done when the commit exists and `git status` shows none of the ticket's files uncommitted, or there is no git repo.

5. **Record.** Write `Proof: <the command or check, and its result>` in the ticket, then `Skills used: <each skill loaded for it>` when its `**Skills:**` line names any (a named skill that could not be loaded is listed with the reason), set `Status: done`, update `state.md`, redraw the run page, and update the plan page when present (`when-present.md`).
   Done when the ticket has its `Proof:` line, and its `Skills used:` line when `**Skills:**` names any.

**A check that fails twice.** The first time a check fails, fix the cause you can see and run it again. The second time the same check fails on the same ticket, do not retry: read `${CLAUDE_PLUGIN_ROOT}/skills/debug/SKILL.md` and run it on that failure, inside the run. When debug ends fixed, rerun the check and go on from step 1. When debug ends in its Stop, or the check still fails after debug's fix, the ticket is `blocked`, with debug's log and the last failing output in `Waiting on:`. Done when the check passes or the ticket is blocked with that log.

## Once, when the frontier is empty

6. **Pin the change.** The fixed point is the commit in `base.txt`; the change is `git diff <base>...jack/<slug>` with its `git log <base>..jack/<slug> --oneline`. The spec is `intent.md` plus the ticket files. For work that is not code there is no diff: the change is the list of files the run produced.
   Done when the diff (or file list) is non-empty and both reviewers can be given it.

7. **Two-part review.** Start two fresh reviewer subagents in parallel; neither sees the other's report. Each returns findings with a quote of the line concerned, a Declined to judge list, and stays under 400 words. Each brief names, with its path, every skill `research.md` marks for check, to load first.
   - **Part one, standards.** Give it the change, the principles, every file in the repo that says how work should be done (`CONTRIBUTING.md`, `CODING_STANDARDS.md`, style docs), and this baseline: a name that hides what a thing does (rename it); the same logic in two places (extract it once); a function busier with another object's data than its own (move it there); fields that always travel together (make them one type); a bare string or number standing for a domain idea (give it a small type); the same switch repeated (one map or polymorphism); one change scattered over many files (gather it); one file changed for unrelated reasons (split it); abstraction or options nobody asked for (delete it); long call chains (hide the walk); a wrapper that only passes calls on (cut it). A documented project standard overrides the baseline; baseline items are always judgment calls; skip what tooling enforces. For work that is not code, part one checks the principles and the project's voice and format rules.
   - **Part two, what was asked.** Give it the change, `intent.md` and the ticket files. It reports what is missing or partial, what was built that nobody asked for, and what looks done but is wrong, quoting the intent or ticket line for each.
   Report the two parts side by side under their own headings; do not merge or rerank them.
   Done when both reports are in, each with its Declined to judge list.

8. **Fix and review again.** Route every finding. Apply all patches in one pass, re-run the proof of each ticket a fix touched, commit as in step 4, and run step 7 once more. Findings still open after the second review go in the report.
   Done when every finding has a verdict and a route, and the second review is in.

9. **Converge.** Run each Done means line of `intent.md` now and write pass or fail, with the check and its result, under Converge in `state.md`. Each failing line becomes a new ticket appended to `issues/` (next number, `Status: ready`) and goes back through the build skill and steps 1 to 5. Then converge again. At most three rounds; a line still failing after that is reported as unproven with its last output.
   Done when every Done means line passes, or the third round is done and each failing line is in the report.

Set `Stage: look-back` in `state.md`, then follow "Next stage" in `run-folder.md` in the same turn: read `${CLAUDE_PLUGIN_ROOT}/skills/look-back/SKILL.md` in full and go on. Inside a run the check is not the last stage.

Done when every `done` ticket has a `Proof:` line, the whole-change review has no open finding (or each open one is in the report), and Converge lists every Done means line. Report pass, fail and unproven separately.

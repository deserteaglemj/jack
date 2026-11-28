---
name: debug
description: "Jack's debugger: finds the root cause of a failing test, check or command, pins it with a test that fails first, fixes it at the root, guards each layer the bad value passed, and proves the fix on the full suite. Type /jack:debug <what fails>, or reach it through jack (debug this, why does X fail); the check stage calls it on a second identical failure."
disable-model-invocation: true
---

# Debug

Goal: the failure is gone because its cause is gone, and a test proves it.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md`, the ticket part of `templates.md` and the pitfalls part of `templates-project.md` before step 1.

**Inside a run** (called by check or build): the failure belongs to a ticket. Write the `Red:`, `Debug proof:` and `Pitfall candidate:` lines in that ticket, and work in the worktree the ticket is built in. The ticket's own `Proof:` line stays the check skill's to write, after debug hands back.

**Used alone** (typed as `/jack:debug`, or "debug this", "why does X fail"): run "First run in a project" (`run-folder.md`) if `.jack/homes.md` is missing. The failure is what the request names. The `Red:`, `Root cause:` and `Debug proof:` lines go in your report, and the pitfall goes straight into `.jack/pitfalls.md`. A fix to code is committed only when the request asks for one; otherwise it stays uncommitted and the report says so. Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

**Notes as you go.** Keep a numbered log of every hypothesis, the change that tested it, and the result: in the ticket under `Debug log:`, or in your report when used alone. A hypothesis that is not written down was not tested.

**Every step runs, however small the bug.** "A quick fix" is not a reason to skip one. Typed alone, the reply itself carries the record: a literal `Red:` line (the failing command and its message, before the fix), a `Debug proof:` line (the commands rerun after the fix and their results), and a `Root cause:` line naming the function or line at fault. A new test that calls the faulty function directly is always written, and it is committed together with the fix whenever the fix is committed (inside a run, or alone when the request asks for a commit): an existing test that fails at the symptom does not pin the cause.

## Steps

1. **Reproduce.** Find one command that shows the failure every time it runs. Run it three times, as three separate runs, and read each output: one failing run is not a reproduction. If it fails only sometimes, the failure has a condition (order, timing, data, environment): find it and add it to the command until the failure is certain.
   Done when one command fails three runs out of three, and its failing output is quoted in the log.

2. **Trace back to the cause.** Start at the symptom (the error line, the wrong value) and ask what handed it the bad input. Follow that caller, then its caller, back up the chain until you reach the first place the value goes wrong. The place where the error shows is rarely where it starts: a fix there hides the cause. When the chain is unclear, add a temporary print or stack trace at each hop and rerun the step 1 command.
   Done when the log names the first wrong value, the file and line that produced it, and every hop from there to the symptom.

3. **One hypothesis at a time.** State one cause in one sentence ("the cache key drops the user id, so two users share a result"). Test it with the smallest change that would prove it right or wrong. Write the hypothesis, the change and the result in the log. A wrong hypothesis is undone before the next one starts. Never stack two changes.
   Done when one written hypothesis is confirmed by its test, or three have failed (see Stop below).

4. **Pin the cause.** Write a test that fails because of the confirmed cause, at the narrowest public interface that reaches it (for work that is not code: a check that reads the wrong result). Run it and see it fail for that reason. Write `Red: <command> failed with <message>`.
   Done when the `Red:` line is written and its message matches the cause, not some other error.

5. **Fix at the root.** Change the code at the line step 2 found, not where the error showed. Remove every temporary print from step 2.
   Done when the step 4 test passes and the step 1 command no longer fails.

6. **Guard the path.** List each layer the bad value passed on its way to the symptom (where it enters, the logic that used it, the environment it ran in). Where a check at that layer is cheap (a validation, an assert, a clear error), add it, so the same kind of bad value is stopped early next time.
   Done when every layer on the list has a guard or a one-line reason it gets none.

7. **Prove it.** Run, in this order: the step 4 test, the tests beside it (same file or module), and the project's full suite. Read every result.
   Done when all three are green in runs you made in this step.

8. **Record.** Write `Debug proof: <the three commands and their results>`: in the ticket inside a run, in your report when used alone. Write the cause as a pitfall candidate: `Pitfall candidate: <the mistake in a few words>: <what avoids it>` in the ticket (look-back decides whether it qualifies), or, used alone, a new `P<n>` in `.jack/pitfalls.md`.
   Done when the `Debug proof:` line and the pitfall candidate (or the `P<n>` entry) are written.

## Techniques

- **Wait on conditions, not time.** A test that sleeps for a fixed time and then checks is flaky by design. Replace the sleep with a loop that checks the condition (the file exists, the row is written, the event fired) every few milliseconds, with a timeout that fails loudly and names what it waited for.
- **Find the polluter.** When a test passes alone and fails in the full suite, an earlier test leaves something behind (a file, a global, a row). Run the suite's test files one at a time in order and check for the leftover after each; the first file after which it appears is the polluter. Halve the list to go faster on a big suite.
- **Read the whole error.** Read the full message and stack trace before forming a hypothesis: the line number, the value and the first frame in this project's own code usually point at step 2's starting place.
- **Compare with a working case.** When a similar path works, list every difference between it and the failing one; the cause is among them.

## Stop

Three failed hypotheses mean the design is wrong, not the guesses. Stop fixing. Write what each hypothesis showed and what the design question is ("each fix moves the failure to another caller of the shared state").

- Inside a run: the ticket goes `blocked` with `Waiting on: <the design question and the log>`. The caller (check or build) takes it from there.
- Used alone: report the log and the design question as unresolved; change nothing more.

Done when the failure is fixed with its `Red:`, `Debug proof:` and pitfall candidate written, or the Stop is reported with all three hypotheses and the design question.

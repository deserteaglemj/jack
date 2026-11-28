# Cold walkthrough

One fresh helper (Sonnet, 2026-11-28, about 183,000 tokens over both parts), given only this skill's path and a hook request in an empty scratch folder. It had never seen the skill before part one; for part two the same helper re-read the changed skill. Two parts, because part one ended where the skill says to end.

## Part one

Request: "Make a hook for this project that stops a Bash `git commit` whose message is just `wip` (any letter case)."

| Step | Result |
|---|---|
| 1 Earn it | Met, and it ended the job. The helper scanned 7,779 transcripts: 8,640 `git commit` calls in 539 sessions, none with a message that was just `wip`. It applied "ends the job here: report the numbers and build nothing" and wrote no file. |
| 2 to 7 | Not run. |

Stumbles, each fixed in the skill:

- Which transcripts to search (this project had none): step 1 now says every project the hook would run in.
- No way to say "build it anyway": step 1 now has that exception, with `base rate: zero, built on request` carried into the report.
- "A count of zero, or false alarms that outnumber catches" was unclear with both at zero: it now reads "zero catches".
- Whether "make a hook" means install it: step 6 now says a request that did not say to install gets the hook built, tested and not wired.

## Part two

Request: the same, plus "Build it anyway, whatever the count; do not install it." The helper re-read the changed skill.

| Step | Result |
|---|---|
| 2 Read the current spec | Met. It saved the reference, printed five sections with `section`, and quoted the input fields, the deny output, that PreToolUse can block, and that `onFailure` needs Claude Code 2.1.295. |
| 3 Spec card | Met. PreToolUse, Bash matcher, project scope, a gate; two must-fire cases, one must-pass, two near misses. |
| 4 Failure policy | Met. The header states the kind, deny on unreadable input, the off switch `WIP_COMMIT_GUARD=off`, a 5 s timeout and a 200 ms budget; cases for the off switch and a missing command. |
| 5 Test first | Met. `Red: 21 cases, 12 failed, median 19 ms (budget 200 ms)` (against a missing script, as the skill then said; re-run against `true` after the fix below: `21 cases, 7 failed`), then `21 cases, 0 failed, median 23 ms (budget 200 ms)`, with the command string the config would hold. |
| 6 Wire and validate | Met by "built, not wired": the exact entry is in a file, no settings file was touched. |
| 7 Prove it live, then recount | Unproven: not wired, so no live call; the recount is booked with a provisional date. |

Stumbles, each fixed in the skill:

- Red against a missing script was weak: Python exits 2 for a missing file and the runner reads exit 2 as deny, so every must-fire case passed before the hook existed. Step 5 now runs the red against `true`, and `references/failure-policy.md` has "A script that is not there".
- The 50 ms budget's "every tool call" was unclear for a hook behind a Bash matcher: the budget line now splits by matcher or no matcher.
- No real cases to take from step 1: step 3 now says to invent them and say so.
- Whether this machine's hook-wiring skill applies when nothing is wired: `references/wiring.md` now says it does not.
- The command string used `CLAUDE_PROJECT_DIR`: step 5 now says to export the variables the command uses.
- Step 7 could not be met without installing: it now says what a built, not wired hook reports.

Left as the hook author's call, not the skill's: how loosely to match (a second `-m`, an unbalanced quote, `bash -c "..."`, `-F file`). The helper listed each as a guess; the spec card's near-miss line is where such calls are written down.

The helper's own files from part two are kept beside this file in `walkthrough/`: its spec card, cases file, hook and the config entry it proposed.

## What this does not prove

One helper, one request, one model. Steps 6 (real wiring) and 7 (live proof and the recount) were never exercised end to end. No scored eval was run.

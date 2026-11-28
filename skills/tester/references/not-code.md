# Work that is not code

Writing, research, a release, a file move or a setting has no test suite, so the ticket's `Proved by:` line names proof a reader can run (the tickets skill). The same order holds: the check first, run against the missing work, then the work.

## Checks that can fail

| The claim | A check that can fail | A known-bad sample it must fail |
|---|---|---|
| A file or section exists | Read it back from disk (`test -f`, a `grep -c` on the heading) | The path with one letter changed |
| A count is right ("15 skills") | Count the source itself (`ls skills/*/SKILL.md \| wc -l`) and compare with the written number | The written number plus one |
| A link or reference works | Open it (`gh api`, `curl -sI`, the file at that path) and read the status | A link with a typo |
| A version or setting changed | Read the installed or deployed copy, not the file you edited | The old version string |
| A list is complete | Compare it with its source by script (two sorted lists, `comm -3`) | The list with one item removed |
| Writing meets a standard | A fresh reviewer against a stated rubric, quoting the line for each finding | A draft with one rubric rule broken on purpose |
| A forbidden thing is absent (an em dash, a secret, a private path) | A grep over every file in scope, with the count | A copy with one planted |

## Rules

- **The source, not your memory.** A count, a list or a fact is checked against the thing it describes, read now.
- **The end state, not the steps.** Check what is left on disk, in the repo, on the page; not the transcript of doing it.
- **A rubric review gets a planted fault.** Before trusting a reviewer's pass, give it (or a twin reviewer) a sample with one known fault and see it find it. A reviewer that passes the planted fault is not a check.
- **Unrun is unrun.** A step that could not run (no network, a paid run not approved, a live session not open) is reported as unproven with the reason, never as a pass.

## Red and green

Red: run the check before the work and keep the failing output (the file is missing, the count is 14, the link is 404). Green: the same check, word for word, after.

Done when each claim has a check from the table or one like it, its red and green lines are on file, its known-bad sample failed, and anything not run is listed as unproven.

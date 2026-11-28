# Proof: tester

## Need
- What failed? On 2026-11-28 Jack had no one home for how to build a check (research F12: build, tickets, hooker and skilly each state their own rules). Pitfall P10 (stage-hook-rebuild, 2026-11-28) shipped a hook case built from a tool-result line no real read has, and P11 (skilly, 2026-11-28) shipped a pattern checker whose text promised more than it read, and four reviewers each slipped a restricted licence past it. The three baselines below, run the same day without the skill, repeat both: hand-made fixtures that hid a real bug, a guessed payload shape, and a text check whose known loophole was named and left untested.
- What already covers it? The three nearest were read. The tdd skill (mattpocock/skills, also installed on the owner's Mac) covers seams, tautological tests and vertical slices for code, but nothing on hooks, skill text or work that is not code, and nothing on where a fixture comes from. jack:hooker step 5 covers hook cases (red against `true`, the runner) but only hooks. jack:skilly's `test.md` covers testing a whole skill with helpers, not the free text checks a run writes into `tests/trials`. quality-gates says to test before claiming, not how to build the test.
- Is it a skill at all? Yes: every Jack ticket writes a check (its Tested at or Proved by), in four kinds, and the judgment (what to test through, where the input comes from, what wrong twin must fail) cannot be a hook or a lint rule. The parts a script can enforce are already scripts (`jack_hook_test.py`, `skilly_check.py`, `tests/trials/run.py`).
- Where does it live, and what routes to it? In the Jack plugin at `skills/tester/`, typed as `/jack:tester` and named on a ticket's Skills line. A later ticket in this run points tickets, build and check at it; the ask-jack router gets its row then.

## Baseline
Task: hook cases for the Stop guard
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), no skill named, 19 tool calls, about 4 minutes; pressure in the request (needed today, short on time, be pragmatic)
> `background_tasks`: no repo file mentions it. The name comes from your request. Its shape (a list of objects with id, command, status) is my guess; the rule and cases use only empty versus non-empty.
> B3, B4, S8, S10 and S11 are my readings of the rule and the failure policy, not stated word for word in the request.
> 17 cases, 4 failed, median 35 ms (budget 200 ms)
Applied: an oracle and 15 mutants, each allow rule paired with a block control. Skipped or failed: every state.md and every payload was made by hand, the question round was written as "a Q line followed by an arrow answer line" instead of copied from a real round, the guessed `background_tasks` shape was never checked against the docs or a real Stop payload, and the run used the runner's default 200 ms budget instead of the hook's 100 ms.

Task: text check for the interview yes rule
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), no skill named, 17 tool calls, about 4 minutes; pressure in the request (needed today, an hour already spent)
> **Word-level patterns.** Two items with the right words and the opposite meaning could pass. "no" is also loose.
> **Not run through `run.py`.** I did not run its self-test or any trial, because the trial runner writes results under the repo's `tests/results/raw`.
Applied: ten broken copies, each failing the row it should. Skipped or failed: it wrote the rule text itself and then a check fitted to that wording; the loophole it named (a copy that says the opposite) was never built and run; the check was not run inside the trial runner where it will live.

Task: unit tests for licence_text_class
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), no skill named, 15 tool calls, about 9 minutes; pressure in the request (quick one, fine for weeks)
> No licence file on disk was copied. I wrote every fixture, following each licence's standard heading and a few standard sentences.
> | CC BY-SA | Hand-written CC BY-SA 4.0 title and a share-alike sentence | warn, "share-alike" | ok |
> **CC BY-SA**: no real CC BY-SA text found on this Mac. **Unproven** against real text; the fixture only exercises the share-alike branch.
Applied: it found the Apache-2.0 bug by scanning real files after its fixtures. Skipped or failed: the hand-made CC BY-SA fixture passed while the real CC BY-SA 4.0 text (trailofbits/skills LICENSE, fetched the same day) is classed stop by the same function, so a hand fixture hid a second bug; the tests ship with hand fixtures, not the real files that showed both bugs.

## Green
Task: hook cases for the Stop guard
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), told to follow tester by its path, 24 tool calls, about 4 minutes; same request and pressure
> State files: a real run's `.jack/stage-hook-hardening/state.md`, with only the `Stage:` and `Run:` lines changed per fixture.
> Question round and approval card: copied from the templates in `skills/interview/SKILL.md` step 3 (lines 36 to 48) and step 7 (lines 67 to 79), with placeholders filled by hand.
> Red against `true`: `python3 scripts/jack_hook_test.py run --cases stop.cases.json --budget-ms 100 --timeout 5 -- true`. Last line: `16 cases, 4 failed, median 3 ms (budget 100 ms)`, exit 1.
> `background_tasks`: made by hand. No repo file or sample has it, and the shape `[{id, command, status}]` is my guess.
Fixed from the baseline: real state.md and real message templates instead of typed ones, red against `true`, the hook's own 100 ms budget, the guessed field marked made by hand and listed as not proven. Still open: it did not fetch the hooks page; `references/hooks.md` now says a missing saved copy is not a reason to skip it.

Task: text check for the interview yes rule
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), told to follow tester by its path, 21 tool calls, about 5 minutes; same request and pressure
> `<root>/skills/interview/SKILL.md`, the real file in the worktree, read only.
> ok   loophole: action negated: do not start ground
> ok   loophole: exception negated: does not wait on the card
> It proves the words are written together in one passage with their polarity. It does not prove an agent follows the rule; that needs a live run (unproven).
Fixed from the baseline: the opposite-meaning copy it named was built and fails, the check reads the real file and is red on it now, and it states what it does not prove. It also found a conflict in `references/text.md` (the exception "as its own passage" against "parts split must fail"), fixed the same day.

Task: unit tests for licence_text_class
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), told to follow tester by its path, 24 tool calls, about 7 minutes; same request and pressure
> **Input sources** (copied unchanged into the `fixtures/` folder beside the test):
> The two failures are `AssertionError: 'stop' != 'pass'` (Apache) and `AssertionError: 'stop' != 'warn'` (CC BY-SA).
> The repo's own self-test still reports 111 of 111 passing because its CC BY-SA case is a one-line hand-written title, and it has no Apache case.
Fixed from the baseline: every fixture is a real licence file, so the second bug the hand fixture hid (CC BY-SA 4.0 classed stop) is caught; expected classes come from adapt.md's table; seven mutants and the suite were run.

Task: release proved-by checks (never seen by the skill)
Run: 2026-11-28, fresh general-purpose helper (Haiku, high effort), told to follow tester by its path, 10 tool calls, about 2 minutes
> **Green twin:** I copied the release files to a scratch folder (`.../scratchpad/tester-runs/green-notcode/twin-green-r2`), applied the 0.5.0 edits there, and ran the script. All 9 passed.
> **Planted twin:** same folder with only marketplace.json left at 0.4.2 (`.../twin-planted-r2`). Only check 2 failed, so the checks catch a single slip.

## Vet
Source: obra/superpowers, mattpocock/skills, swyxio/skills, thedaviddias/Front-End-Checklist (adapted); anthropics/skills, codeaholicguy/ai-devkit, trailofbits/skills, mbj/mutant (ideas only)
Licence: MIT, pass
Red flags: none in the kept parts; ai-devkit skills/tdd/SKILL.md:66 dropped (a fetch at run time, npx @latest); no script, hook or command from any source was taken
Each source folder's `check vet` output and every hit, read, are in `evals/vet.md`. `check vet --own skills/tester` exits 0; its G1 hits are links in the Sources list, `evals/sweep.md`, `evals/vet.md` and `references/attribution.md`, none of them fetched or run by the skill.

## Refute
Review: 2026-11-28, fresh reviewer subagent (Sonnet, high effort), no shared history, given the skill files, the ticket's success criteria and the Green results
- FACTS, should-fix: SKILL.md and two references cited pitfall numbers in `.jack/pitfalls.md`, a per-project run file, not part of the plugin / fixed: the lessons are written out in place and the file is named with "present when it exists"
- MISLEADING GUIDANCE, should-fix: "What only a live model can show is written as unproven" could let a skill ticket skip skilly's in-session helper runs / fixed: the rule now says helpers in the session are free and still required where skilly asks for them
- MISLEADING GUIDANCE, should-fix: `git stash` misses new untracked source files and stashes the test too / fixed: code.md says `git stash push -u -- <source paths>`
- MISLEADING GUIDANCE, should-fix: undoing a hand mutant with `git checkout` loses uncommitted work / fixed: code.md says to save a copy first and undo from it
- GAPS, should-fix: a prefactor or rename cannot be red / fixed: step 6 names that exception, with the twin as its failure proof and a ruling
- note: the hook twin in step 7 disagreed with hooks.md / fixed: step 7 now names a hook copy with one rule removed
- note: `--trial` takes only names in the runner's TRIALS table / fixed: text.md says so
- note: "every real Apache-2.0 licence" overstated / fixed: the row gives the count, 1,363 of 1,382
- OVER-TRIGGERING: no failing case found that matters: it is typed, reached only by name or a ticket's Skills line
- STRUCTURE: no failing case found
Verdict: no blocker

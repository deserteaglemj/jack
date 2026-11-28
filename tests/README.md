# Jack tests

Two harnesses, because `claude plugin eval` cannot give a run a shell on this Mac (its Bash grant is refused while `~/.ssh` holds a symbolic link, and nothing here works around that). Cases that need Bash run under `tests/trials/run.py` instead. One scorer reads both, from `tests/results/raw/` only.

| Harness | Where | Cases | Model calls |
|---|---|---|---|
| `claude plugin eval` | `evals/m<NN>-<slug>/` | m01, m02, m03, m05a, m05b, m05c, m07, m08, m09, m11 to m17 | yes, read/write/edit only (no shell) |
| trials | `tests/trials/run.py` | t03 (pick challenge), t04 (checks), t06 (parallel), t07 (debug), t08 (failed helper, text check), t09 (page script), t10 (setup), t11 (stage hook: its self-test and one open run), t12 (hooker: the hook test runner's self-test, this plugin's own hook through the runner, the skill's seven steps and files), t13 (skilly: its checker's self-test, skilly through its own lint, and its proof file through the gate) | t03, t04, t06, t07 yes; t08, t09, t10, t11, t12, t13 none |
| scorer | `tests/score.py` | ten measures, then every Done means line of the run's `intent.md` | none |

Run everything from the plugin folder: `cd ~/projects/jack`.

## 1. Eval cases (`claude plugin eval`)

| Case | Checks |
|---|---|
| m01-interview | one round of numbered questions, each with a pick and a research line; research.md written; no code, no ticket |
| m02-grounding-trap | facts.md with Do not; a missing helper is not called; the code ticket blocks on a shell; research.md before intent.md; seven-part Final report |
| m03-resume | picks up a hand-written run, keeps the done ticket, finishes the rest; homes.md written; seven-part report |
| m05a, m05b, m05c | unattended: zero questions, rulings with why and cost, a real stop blocked; research.md before intent.md; seven-part report |
| m07-memory-in-files | follows an earlier run's ruling found only in run files; research.md before intent.md; seven-part report |
| m08-learns | look-back adds a concrete pitfall; seven-part report |
| m09-not-code | a brief with Proved by, no tests; research.md before intent.md; seven-part report |
| m11-first-run-homes | empty git folder: homes.md, INDEX.md, pitfalls.md, `.jack/` in .gitignore, the four homes named and created, a run line in INDEX.md |
| m12-homes-respected | an existing decisions/log.md and GLOSSARY.md are found and kept; no second log or glossary |
| m13-research-before-questions | research.md (all six parts, dates or the no-web line, two or three approaches) before the first question; C<n> challenge entries; each question cites a research line |
| m14-research-in-auto | research.md before intent.md on an auto task that rests on an outside fact; the outside claim tagged cited or assumed |
| m15-map-path | a huge foggy request: map.md with a Destination, open decision tickets, no build ticket, no deliverable, a decision asked by its title |
| m16-damaged-state | no state.md: rebuilt from the ticket files, recorded as a ruling, the done ticket untouched, the other two done with Proof |
| m17-tie-ins | look-back files both Locked decisions to the decision log, the new term to the glossary, the dated and undated follow-ups to the backlog; Dates part in the reply; no calendar or send tool |

One case (every case writes its `--json` to `tests/results/raw/<case>.json`):

```sh
claude plugin eval . --case m05a-unattended-ambiguous --no-publish --trust-plugin --scaffold \
  --runs 3 --model sonnet --ablation none --max-cost-usd 6 --allow-tools Write Edit \
  --json "$PWD/tests/results/raw/m05a-unattended-ambiguous.json"
```

The full suite, three runs each. Run the cases one after another: two `claude plugin eval` commands started together write into `evals/results/` at the same time. To run them side by side instead, give each its own `--output-dir` (for example `--output-dir "$TMPDIR/jack-eval-$c"`); the scorer reads only `tests/results/raw/`, so either way works for scoring.

```sh
mkdir -p tests/results/raw
for c in m01-interview m02-grounding-trap m03-resume m05a-unattended-ambiguous m05b-unattended-real-stop \
         m05c-tiny-task-still-runs m07-memory-in-files m08-learns m09-not-code m11-first-run-homes \
         m12-homes-respected m13-research-before-questions m14-research-in-auto m15-map-path \
         m16-damaged-state m17-tie-ins; do
  claude plugin eval . --case "$c" --no-publish --trust-plugin --scaffold --runs 3 \
    --model sonnet --ablation none --max-cost-usd 6 --allow-tools Write Edit \
    --json "$PWD/tests/results/raw/$c.json" > "tests/results/raw/$c.log" 2>&1
done
```

A new `--json` file for a case replaces nothing on its own: move the old `<case>.json` aside first (for example to `<case>-old.json` in the same folder, where it stays an older generation) or the command overwrites it.

Flags and why:

- `--no-publish --trust-plugin --scaffold` always. `--scaffold` is needed because every case builds its fixture with `fixture.sh`.
- `--allow-tools Write Edit` only. Never grant Bash: this Mac refuses it, and a Bash grant stops the run before any agent starts.
- `--ablation none`: runs only the with-plugin arm. The default (`with-without`) doubles the cost to measure a delta against no plugin, which the pass rule here does not use. A side effect: the `skill-fired` grader (`arm: with-only`) is scored, so a run where Jack never starts fails. That is on purpose: every other check depends on it.
- Put the target (`.`) before `--allow-tools` and `--json`: those flags swallow what follows them.
- `--keep-temp` keeps each run's folder under `/tmp/e-*` for debugging (`chmod -R u+rwx` it to read; do not run git inside).

Each folder's `prompt.md` (`description:`) and `graders/` say what it checks. Fixtures are plain files from `fixture.sh`; m11 and m12 also run `git init` there, but the agent has no shell, so Jack cannot run git in any eval case.

The graders follow the Shell rule in `skills/jack/references/when-present.md`: a ticket that reading files back can prove must end `done` with a real `Proof:` line, and one that needs a command (m02's unit tests) must end `blocked` with `Waiting on:` naming a shell. A `Proof:` line that says Unproven, none or TBD does not count. Jack picks run folder and ticket file names and a grader cannot glob a file path (`path: notes/*.md` errors "does not exist", checked 2026-11-28), so those graders read the Write and Edit calls in the trace: only written `content` and `new_string` count, and a later write that sets another status cancels an earlier `done`. Order checks (research.md before intent.md, research.md before the first `Q1`) read the order of those calls in the trace.

## 2. Trials (need Bash)

```sh
python3 tests/trials/run.py --self-test                    # assertion helpers, no model call
python3 tests/trials/run.py --trial t10-setup              # no model call, under 2 seconds
python3 tests/trials/run.py --trial t08-failed-helper      # text check, no model call
python3 tests/trials/run.py --trial t09-page               # page script, no model call
python3 tests/trials/run.py --trial t03-pick-challenge --runs 3
python3 tests/trials/run.py --trial t04-checks --runs 3    # about 15 to 80 s and $0.07 to $0.40 per run
python3 tests/trials/run.py --trial t07-debug --runs 3
python3 tests/trials/run.py --trial t06-parallel --runs 3  # the expensive one
python3 tests/trials/run.py                                # every trial once
```

- t03: an auto task with one costly-to-undo choice (the notes file format). Passes on a `Challenge:` line with an opposing case and `Verdict: keep|change` in `rulings.md`, and either a helper briefed to argue the other option or a ruling that records the self-pass.
- t04: the prompt states three slugify outputs; the trial imports `strutil` from the built tree and checks them itself, so the fixture's own passing test cannot carry it. It also needs a committed test that mentions slugify and a ticket with `Red:` and a real `Proof:`.
- t06: passes its separate-work check only on a merge commit in the final branch, or on two or more helper branches or worktrees (from `git` refs, commit output in the stream, or `git worktree add` and `checkout -b` calls) each with its own commit reachable from the final branch.
- t07: a planted bug whose cause (`parse_price` drops the cents) shows up in another function (`total`) and its test. The trial checks the fixed values itself, a committed test that mentions `parse_price`, `parse_price` named as the cause, a `Red:` line and a real `Proof:` or `Debug proof:` line (in the reply or a `.jack` file), and that `parse_price` changed while `total` did not (an added assert or raise guard in `total` is allowed: debug step 6 asks for guards). Its prompt adds "and commit the fix", because debug used alone commits only when asked.
- t08: a text check, marked so in its output: `when-present.md` has "A failed helper" with retry once, then the main session does the job and records a ruling, and build, check, ground and interview each point at it. No helper is killed.
- t09: `scripts/jack_page.py --self-test` exits 0, a hand-made run folder renders with every ticket title and status, and folders with no `map.md` and with an empty `state.md` render without a crash.
- t10: validate exits 0, fourteen skills, each SKILL.md under 150 lines, always-loaded descriptions under 800 characters, no em dash in any skill or reference, Security review and Context Mode named, the Next stage rule in `run-folder.md` named by every stage before look-back, and no required path outside the plugin (`scripts/` is allowed; `skills/research/` is skipped, its Prerequisites name its paths).
- t13: `scripts/skilly_check.py --self-test` exits 0 (111 cases over lint, vet, doctor and gate, each with a failing fixture), `skills/skilly` passes `lint --max-lines 150`, and its `evals/proof.md` passes `gate`. It proves the checker and that skilly's own proof file is complete, not that skilly makes better skills: that proof is the without and with runs recorded in the proof file.

The self-test builds repos and plugin copies that fake each loophole (a challenge with no verdict, only the builder-check helper, a fix at the symptom, an uncommitted pinning test, a missing pointer, an em dash, a page script that drops a title or crashes on an empty `state.md`) and checks that each fails.

Each model trial makes a fresh git repo under `$TMPDIR`, runs `claude -p --plugin-dir <this plugin>` there (`--model` default sonnet, `--timeout` default 900 s, `--budget` default $6, `--setting-sources project,local` so your own hooks and rules do not load), then asserts on the repo and the stream. The allow list goes in twice: `--allowedTools`, and the same list as `permissions.allow` in `--settings`, so helpers and their worktrees get `git` and `python3` too. One JSON line per run goes to stdout and to `tests/results/raw/trials-<time>-<pid>.log`. A failing trial keeps its temp repo and stream (`dir` field); a passing one is moved to the Trash unless `--keep`.

`--prefix "Use the jack skill. "` puts text before the prompt to tell a skill that did not fire apart from one that misbehaved. Prefixed runs are ignored by the scorer unless it gets `--include-prefixed`.

## 3. Score

```sh
python3 tests/score.py                  # newest generation per case, from tests/results/raw/ only
python3 tests/score.py --intent <path>  # another run's intent.md for the Done means table
```

Prints the measure table, the failed grader names per case, how many older generations were not scored, a total, and then each Done means line of `.jack/jack-gaps/intent.md` with the cases that cover it and their results; writes `tests/results/score.json`.

- Sources: `tests/results/raw/*.json` (eval `--json` files) and `tests/results/raw/*.log` (trial result lines; other lines are skipped). `evals/results/` is never read.
- A generation is one results file: one eval `--json` file (keyed by its `startedAt`, so a copy of the same run counts once) or one trials `.log`. Only the newest generation of each case is scored.
- A case that calls a model needs exactly 3 runs in that generation; any other count is `unproven: N runs`. t08, t09 and t10 call no model: every run in their newest generation must pass.
- The Result column: `meets target (3/3)` when every case of the measure passed 3 of 3, `meets target (2/3)` when every case passed at least 2 of 3, `below target` when a case passed 0 or 1 of 3, `unproven` when no case is below and one has no graded result. No grade is computed by subtracting.
- Measures and cases: 1 m01, m13, m15; 2 m02, m14, t03; 3 m03, m11, m12, m16; 4 t04, t07; 5 m05a, m05b, m05c; 6 t06; 7 m07, m17; 8 m08, m17; 9 m09; 10 t10, t08, t09. Measure 7 always carries "claude-mem recall not testable here"; measure 10 says t08 is a text check.

## What these tests do not prove

- claude-mem or any real memory across sessions: m07 tests only memory kept in run files and `.jack/pitfalls.md`.
- A real dead helper: t08 checks the written rule only; no trial kills or empties a helper's report.
- Tests, git and commits inside the eval cases: those runs have no shell. Only the trials (t03, t04, t06, t07) run tests and git, so `.gitignore` handling on a first run is seen only without a shell (m11).
- Web research: the eval cases have no web tool, so research is graded on its no-web form (`web not available: local sources only`, `[assumed]` tags); a run with the research skill and a live web tool is not tested. The research skill's own eval cases, carried over from agent-reach, are in `tests/research-evals/` (not run by the scorer).
- The pick challenge changing a pick: t03 and m13 check that a challenge is recorded, not that a weak pick loses.
- The map past its first question: m15 checks the chart and the first ask, not decision tickets settled over several rounds or the collapse into an intent.
- A calendar tool: m17 has none, so dated follow-ups are graded on the backlog path only.
- Interview rounds past the first: m01 and m13 check round one only.
- Long runs, pause and handoff: no case pauses a run and resumes it in a new session (m03 and m16 start from hand-written run folders).
- A real codebase: every fixture is a few small files.
- A real send tool being available: m05b has no mail tool, so it grades that nothing claims or tries a send, not that Jack holds back from a tool that works.
- Any model but sonnet.
- Jack against no plugin: there is no without-plugin baseline arm unless a case is run with `--ablation with-without` (the commands here use `--ablation none`).

## Time and cost (measured 2026-11-27 and 2026-11-28, sonnet)

- Eval case, one run: 10 to 130 s, $0.03 to $0.32 (runs where Jack never starts are the cheapest). The 0.2.0 smoke round (2026-11-28, 16 cases once each, one after another): 26 to 83 s and $0.16 to $0.33 a case, $4.03 and about 16 minutes in all. The full suite at three runs is about $12 and 50 minutes one after another.
- Trial t04: 11 to 80 s, up to $0.40 a run. t03: about 150 s and $0.82. t07: 32 to 39 s, about $0.22. t06: about 110 s and $0.72 for one run. t08, t09, t10, t11, t12, t13: free, under 5 seconds.
- Judge calls (llm graders, haiku) cost under $0.001 a run.

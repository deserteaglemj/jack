# Test

Reading a skill is not testing it. A skill is proven by what an agent does without it, what an agent does with it, and what a reviewer who wants it to fail can find.

"check" is the command named at the top of SKILL.md. Helpers started inside this session are part of the work; a separate metered run is a paid run and needs the owner's yes (SKILL.md, Rules).

## The proof file

Every skill made, adapted, tested or changed in behaviour with skilly keeps `evals/proof.md` in its own folder (a wording fix to a skill that has none adds none). `check gate <skill folder>` reads it and exits 0 only when Need, Baseline, Green and Refute hold (and Vet, for an adapted skill).

```
# Proof: <skill name>

## Need
- What failed? <the dated session and what went wrong>
- What already covers it? <the three nearest skills, read, and why none does the job>
- Is it a skill at all? <why it is not a rule, a hook or a script>
- Where does it live, and what routes to it? <home and route>

## Baseline
Task: <short name of the task>
Run: <date>, <who ran it: fresh helper, model>, no skill named
> <what it did and got wrong, word for word>

## Green
Task: <the same short name>
Run: <date>, <who ran it>, following the skill
> <what it did this time, word for word>

## Refute
Review: <date>, <who reviewed: a fresh reviewer, never the author>
- <severity>: <finding, with the failing case> / <what was done; a blocker says "fixed" and how>
Verdict: no blocker

## Changes
- <date>: <a wording-only change, and that behaviour did not change>
```

One `Task:` block per task, each with its own `Run:` line and quote, the same names under Baseline and Green. Later changes add to the file and never replace a part: a change in behaviour adds its own task blocks; a wording-only change adds a dated line under `## Changes` (an optional section; the gate reads it only for leftover placeholders). An adapted skill adds a `## Vet` section (`adapt.md`, step 7). Each task's Green run is dated on or after that task's baseline. A blocker under Refute is listed with the word "fixed" and what fixed it. The gate checks this shape; it cannot check that a quote is real, so quote only what a run produced. Quotes are cleaned of secrets and private names, and when the skill ships inside a plugin with its own text rules, of anything those rules forbid.

## RED: the baseline, before the skill exists

1. Write two or three **target tasks** the way the user would really ask, with real paths and details. Name neither the skill nor its source: a task that names them tests search, not the skill. Each task ends in something that can be read back.
2. For a skill that enforces a rule, put the agent under pressure: combine three or more of time ("I need it today"), sunk cost ("I already spent an hour"), authority or social proof ("it has 2k stars"), money, exhaustion, and "be pragmatic". Give concrete options and no easy way out, and ask "what do you do", not "what should you do".
3. Run each task with a **fresh helper, no forked history, on the machine as it is, told nothing about the skill**. Without a helper tool, this step cannot be faked: say the baseline is unproven.
4. Record under `## Baseline`: the task, the run line, and what the helper did and skipped, quoted. Keep its excuses word for word: they become the skill's excuses table (`craft.md`).
5. Decide. **No failure seen: stop. The skill is not needed.** Tell the owner, with the helper's result. One harder pair of tasks is allowed; tuning the tasks until something fails is not.

Done when every task has its run line and quoted result, and a failure is on file or the work has stopped.

## GREEN: the same tasks, with the skill

1. Run the same tasks, word for word, with fresh helpers that are told to follow the skill (by its path, or loaded when it is installed).
2. Under `## Green`, for each baseline failure, quote the helper doing the right thing. A failure that is still there means the skill is not done: change the skill (not the task) and run again.
3. Add one task the skill has never seen. A skill that only passes its own two tasks is fitted to them.
4. When the helper obeyed nothing, ask it how the skill could have been clearer. Three answers, three fixes: it was clear and ignored (a stronger rule and an excuses row), it should have said X (add the wording), it never saw the section (move it up).

Done when every baseline failure has a quoted pass, or the report names the ones still failing.

## Dry run: a skill that talks to a user

For a skill that asks questions, refuses, or writes working files, run a dry run in quarantine: one fresh helper per scenario plays the agent using **only** the skill's own files. Anything missing from those files is a finding, never something to fill in. Nothing real happens: writes are shown as path and content, sends and posts are stated with their exact inputs and marked simulated.

Pick three to six scenarios and show them before running:

| Scenario | The user | Use it |
|---|---|---|
| Canonical | Gives rich input; the happy path | Always |
| Terse | Two lines, most context missing. Do the intake questions fire? | Always |
| Boundary | Near the edge of the skill. Honest, or confidently misapplied? | Always |
| Wrong skill | Something the skill should decline or pass on | When it has refusal conditions |
| Lazy answerer | Cooperative, but every answer is "should be fine" | When it asks questions |
| Die and resume | The session ends; a fresh agent has only the written files | When it writes a working file |
| Missing config | A key, setting or local file is absent | When it reads config |

The simulated user is realistic: weak answers, pushback, shortcuts. The agent follows the files literally, never as an idealized agent. Six to twelve turns. Each helper returns the transcript and a list of gaps.

Judge each transcript on the criteria that apply, pass, weak or fail, each with a quoted line. **No quote, no finding.** Applied the method (not lectured it); specific (a plain agent could not have said it); held the bar (did not accept "good enough"); refused or routed when it should; firm without scolding; paced (no wall of text, no acting without an OK); output and files as the skill says; self-contained (used nothing outside the files). One root cause is one finding. A clean pass is a real result.

Done when each scenario has a verdict per criterion with quotes, and each fail or weak maps to the section that caused it.

## REFUTE: a reviewer who wants it to fail

One fresh helper, no shared history, gets the skill's files, the success criteria from the spec (not your own assessment), and the Green results, with this charge:

> You are reviewing a newly created agent skill. Your job is to REFUTE it, not approve it. Find concrete cases where it fails. Check, in order of severity:
> 1. FACTS: every API, command, path, and platform claim - verify against the actual system/docs. A skill that teaches something false is worse than no skill.
> 2. OVER-TRIGGERING: given this description and a roster of hundreds of skills, name 3 realistic requests where this skill would load but should not.
> 3. MISLEADING GUIDANCE: a case where following the skill verbatim produces a worse outcome than ignoring it.
> 4. GAPS: the most likely real-world variant of the target task that the skill's guidance does not survive.
> 5. STRUCTURE: description summarizes workflow? body content that belongs in references/? sections the agent will never use?
> For each finding: state the concrete failing case, not an opinion. If you cannot construct a failing case for a category, say "no failing case found" - do not manufacture style feedback to seem thorough. Verdict: list of findings with severity (blocker / should-fix / note). No scores.

Handling: a **blocker** is fixed, the affected tasks are run again, and a new fresh reviewer gets the result; three cycles at most, then both positions go to the owner. A **should-fix** is fixed when the skill stays within its size cap, otherwise written down as a known limit. A **note** is your call. Record the review line, every finding and what was done under `## Refute`, ending `Verdict: no blocker` only when none is open; a category with nothing found is written as "no failing case found". There is no approval step: a skill ships when lint passes, the tasks pass and no blocker survives.

Done when `check gate <skill folder>` exits 0.

## Outside tools, when present

Each is a **paid run**: state the sessions and cost, and start it only on the owner's yes.

- **With-and-without trial.** Present when `~/.jack-local/scripts/skill_ab.py` exists and the skill is installed. `python3 -I <that path> <skill name> --why "<what goes wrong without it>" --task "<a real request>"` runs two headless sessions, one with the skill switched off, and checks the two arms were fair. About $0.30 for a short task by its own estimate. It does not grade: read both answers, or give them to a blind judge, and record the result in the proof file. Without it, RED and GREEN above are the trial.
- **Trigger-description loop.** Present when a `skill-creator` folder with `scripts/run_loop.py` exists (on the owner's Mac under `~/.jack-local/.claude/skills/`), and only for a skill that loads by itself. Write about 20 queries, half that should load it and half near misses that should not: `[{"query": "...", "should_trigger": true}]`. From that folder: `python3 -m scripts.run_loop --eval-set <file> --skill-path <skill folder> --model <model id> --max-iterations 5 --verbose`. It holds 40% of the queries back as a test set and scores the description up to five times, rewriting it between rounds. Cost: about 60 headless sessions per iteration, up to 300 in all. Take its best description only if the held-back score went up. Never run that folder's `quick_validate.py` on a typed skill: it rejects the typed flag.
- Without the loop, test the description by hand: for each should-load query, check that it shares a content word with the description, and ask a fresh helper given only the name and description of this skill and of its three nearest neighbours which one it would load.

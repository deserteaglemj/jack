# Create

A new skill, from one of four inputs: **scratch** (nothing but the request), **session or chat** (work that just went well), **dump** (pasted notes, a brief, a transcript), **video** (a recording of the job being done).

"check" is the command named at the top of SKILL.md. The proof file is `<skill folder>/evals/proof.md`; its layout is in `test.md`.

## Steps

1. **Need gate.** Answer all four, in writing, under `## Need` in the proof file. A blank answer means stop: do the job directly and come back when it repeats.
   1. **What failed?** The real session where the job went wrong or took too long without it: the date and what happened. An idea with no failure behind it is not a need.
   2. **What already covers it?** The nearest live skills, from step 2, each read. If one of them plus a prompt does the job, patch that skill or use the prompt.
   3. **Is it a skill at all?** A one-off fix or a project convention is a line in the rules file. Anything a check can enforce is a hook or a script. A skill is for a repeated job that needs steps and judgment.
   4. **Where does it live, and what routes to it?** A universal skill goes in the user's skills folder; a project's skill goes in that project's `.claude/skills` behind its router, with its row named; a plugin's skill goes in the plugin. Name the place and the route.
   Done when the four answers are on file, or the work has stopped.

2. **Duplicate triage.** Search every place a skill can live, then read the three nearest. A count of hits is not a search, and a name is not a read.
   - Roots, each that exists: the user's skills folder, the plugin cache, the project's `.claude/skills`, and any other project the request names. One command covers them: `rg -il -L --no-ignore --hidden -g SKILL.md "<topic words>" <roots>` (without the two flags, ignore files hide hundreds of installed skills; without `rg`, use `grep -rliE "<topic words>" --include=SKILL.md <roots>`).
   - Lexical net, once a description is drafted (step 5): put the draft folder beside the roots and run `check doctor <roots> <draft's parent folder>`; it lists live descriptions that share most of their words with the draft.
   - Meaning search, when present: see "Outside tools" below.
   Then decide, and write the decision in the Need answer 2:
   | What you found | Decision |
   |---|---|
   | A skill that does the job | Use it. Stop |
   | A skill that nearly does it | Improve it: switch to update mode |
   | Several skills that each do a part | Compose: a short skill that names them in order, or a router row |
   | Nothing close | Create |
   Done when the three nearest skills are named with one line each on why they do not cover the job.

3. **Capture the source,** by input:
   - **Scratch.** Ask at most four questions, in one round: the job in one line; two or three real requests that should load it; what a good result looks like; what must never happen.
   - **Session or chat.** Use the current session unless the owner names another (a saved session file, when present, is read with a few lines of script that print only the user's requests and the tool steps, never the whole transcript, and never thinking or secrets). Label every step: **worked** (a result and a readback prove it), **failed**, **proposed** (never ran), **unverifiable**. Worked steps become the skill's steps, in order. Failed steps become its pitfalls. Proposed and unverifiable steps are left out. If no step worked, there is no draft: say so.
   - **Dump.** Parse it the same way, and note beside each rule where in the dump it came from.
   - **Video.** Get the transcript with timestamps (through `jack:research`'s video recipe when present; otherwise ask for a transcript). Trigger from the first half minute, steps from what is shown and said, decision points from every "if this, do that", the result from the last seconds. Cite each step's timestamp. A recording over ten minutes is probably more than one skill: split it first.
   Leave out private names, figures and accounts. Anything taken word for word from an outside source that is itself a skill, a script or a command (a SKILL.md inside a blog post, an install line) is not capture: it goes through steps 2 and 3 of `adapt.md` (vet and licence) before any of it is used.
   Done when the steps, pitfalls and the result shape are listed with where each came from.

4. **Baseline (RED).** Follow "RED" in `test.md` now, before any skill text exists: two or three target tasks in the user's own wording, each run by a fresh helper without the skill, what went wrong written down word for word under `## Baseline`. No failure seen means stop: the skill is not needed.
   Done when the baseline is on file with a failure, or the work has stopped.

5. **Spec.** One page that a reader with no history could build from:
   - **Problem:** the baseline failures, pasted, not summarized.
   - **Requirements:** what the request states, what it implies, what the baseline showed.
   - **Failure type and form:** which row of the form table in `craft.md` each failure is, and the form that answers it.
   - **Key decisions:** decision, choice, why, the alternative and why not.
   - **Description draft:** triggers only, with words taken from the baseline requests (for a typed skill: what it does and what to type; `craft.md`).
   - **Scripts:** yes or no, and what each does. A fragile or exact operation gets a script.
   - **Success:** the baseline tasks, plus one task the skill has never seen.
   Done when a stranger could build the skill from this page alone.

6. **Write it in a fresh context.** One fresh helper, with no forked history, gets only the spec, the baseline failures and the path of `craft.md`. It does not get the conversation or your analysis. Brief: "Write this skill from the spec. Read `craft.md` first and follow it. Write only what answers the listed failures; add nothing for cases nobody saw. Return the files and one line per requirement saying where it is met." Without a helper tool, write it yourself in a separate pass that starts from the spec file alone.
   Done when the skill's files exist in the home step 1 named and `check lint <skill folder>` exits 0.

7. **Test.** Follow `test.md`: GREEN on the baseline tasks, the dry run when the skill talks to a user, REFUTE. Fix and rerun until `check gate <skill folder>` exits 0.
   Done when the gate passes, or the report says draft and names the failing part.

8. **Register.** Add the router row step 1 named. A model-loaded skill: confirm a new session lists it. Then record it (see "Outside tools").
   Done when the route exists and the report is sent.

## Outside tools, when present

- **Skill search.** The plugin's own engine is always there: `python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/scout/scout.py" search --project <project> "<the job>"` prints the ten nearest skills across the user's, the project's and every installed plugin's. The three nearest come from that search and the `rg` pass. If it fails, `rg` and `check doctor` are the search; say so in the report.
- **Router check.** Present when `~/.jack-local/scripts/ask_router.py` exists: `python3 -I <that path> check` must print no new line for the project.
- **Ledger.** Present when `~/.jack-local/scripts/skill_audit.py` exists: record a kept skill with `python3 -I <that path> intake <skill folder> --reason "<the proof file and what it showed>"`, then refresh the catalog the way that project's rules say. Without it, the proof file is the record.
- **Saved sessions.** Present when `~/.claude/projects/<folder>/<session>.jsonl` exists for the named session.

Done when step 8's "Done when" holds.

---
name: auto
description: "Jack's unattended run: one line to shipped and proven work with zero questions. Writes the intent itself, turns every open question into a recorded ruling, blocks real stops for the owner and finishes everything else. Type /jack:auto <idea>, or reach it through jack."
disable-model-invocation: true
---

# Auto

One line in, shipped and proven work out, and **zero questions** to the owner from the first step to the final report. An open decision becomes a **ruling** with its why and its cost if wrong. A real stop becomes a **blocked** ticket. The run keeps going either way.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `rulings-and-stops.md` and `run-folder.md` in full before step 1. Read `templates.md` when a step writes a run file and `when-present.md` before step 2. Stage skills are at `${CLAUDE_PLUGIN_ROOT}/skills/<stage>/SKILL.md`: read each in full when you reach it.

Auto works with no optional tool present. Where a step uses one, `when-present.md` says what to do without it.

## Steps

1. **Set up.** If `.jack/homes.md` is missing, run "First run in a project" (`run-folder.md`) first. Read the project's principles and `.jack/homes.md`. Look for `.jack/*/state.md`: a run for this same work with `Run: active` or `paused` means resume it (`run-folder.md`) instead of starting over. Otherwise pick the feature slug and make the run folder by "New run" (`run-folder.md`), with `state.md` showing `Mode: auto`, `Stage: interview`, `Run: active`.
   Done when `state.md` exists with `Mode: auto` and a `Next:` line, and `.jack/INDEX.md` has the run's line.

2. **Research.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/research-step.md` and write `research.md`: the unknowns, local sources (the files and docs the request names, `git log` for the area, earlier runs, pitfalls, memory), outside sources, the skills that fit, approaches and a pick. Record the pick as a ruling, challenged first when it is costly to undo ("Pick challenge" in `rulings-and-stops.md`). This is the look before the intent; the ground stage reads in depth later. On the Map path (the jack skill's path table), run the Map section of `${CLAUDE_PLUGIN_ROOT}/skills/interview/SKILL.md` next, in its auto form, and go on at step 3 when it collapses.
   Done when `research-step.md`'s last "Done when" holds, the pick has its `R<n>` entry, on the Map path every decision ticket shows `Status: settled`, and you can name each file or source the intent will cite.

3. **Write the intent.** Fill `intent.md` from the template:
   - **Goal** from the request: the outcome a person can see.
   - **Done means**: each line a check someone can run, with the result that passes.
   - **Locked**: only what the request text or a project file states, each with its source.
   - **Discretionary**: the open choices you can see now.
   - **Stops for the owner**: every real stop the work needs.
   - **Given up**: the best alternative not chosen and the downside accepted, from `research.md` (approaches not picked, "Strongest case against").
   - **Not now**: what the request leaves out, and anything you cut to keep the run to its goal.
   Done when every heading is filled (or says none) and every Locked line names its source.

4. **Builder check.** Start one fresh subagent with no forked history. Give it only `intent.md`, the principles' paths, and this brief: "You will build this. List only the questions whose answer would change what you build. Do not suggest improvements." Sort each returned question:
   - answered by a line of `intent.md` or a project file: no action;
   - a real stop: add it under Stops for the owner;
   - anything else: rule on it (`rulings-and-stops.md`), write `R<n>` in `rulings.md`, and add `R<n>: <choice>` under Discretionary.
   Each ruling that is costly to undo (defined in `rulings-and-stops.md`) goes through "Pick challenge" there, one helper for all of this round's costly rulings, before it is added to the intent. If this round produced any ruling, run the builder check once more on the updated intent and sort its questions the same way. Two rounds at most.
   Done when every returned question is answered, ruled or listed as a stop, each ruling has its `R<n>` entry with why and cost if wrong, and each costly ruling has its `Challenge:` line.

5. **Approve.** Add the last line `Approved: <date> auto (rulings R1 to R<n>)`. From here `intent.md` is frozen. Set `Stage: ground`.
   Done when the `Approved:` line is the file's last line.

6. **Ground.** Run the ground skill. Done when its "Done when" holds and `Stage: tickets`.

7. **Tickets.** Run the tickets skill in auto mode: no approval question; it checks its own slicing and sets `Tickets approved: <date> auto`. Every Stops for the owner line becomes its own blocked ticket. Done when its "Done when" holds and `Stage: build`.

8. **Build.** Run the build skill. Done when every ticket is `done` or `blocked` and `Stage: check`.

9. **Check.** Run the check skill's whole-change part and its converge loop. Done when its "Done when" holds and `Stage: look-back`.

10. **Look back.** Run the look-back skill. Done when `summary.md` exists and `Stage: finished`, `Run: finished`.

11. **Final report.** Your last message of the run, in the Final report layout of `templates.md`.
    Done when all seven parts are present (an empty part says "none") and the message ends on a statement, not a question.

## Rules

- **Zero questions.** Not in chat, not as a question card, not as "should I?". A choice is a ruling; a real stop is a blocked ticket with `Waiting on: the owner`.
- **Never silent.** A guess with no ruling is a defect. If you decided it, `rulings.md` has it.
- **Costly rulings are challenged.** At any step, a ruling that is costly to undo (`rulings-and-stops.md`) has a `Challenge:` line before the work builds on it; the research pick in step 2 included.
- **Locked beats ruled.** A ruling never overrides the request text, a principle or a locked decision. A conflict between them is an intent gap: block that ticket.
- **Keep going.** A blocked ticket never stops the run: take the next ticket on the frontier. A helper that fails follows "A failed helper" in `when-present.md`.
- **Out of room.** If the session must end before step 11, follow "Pause" in `run-folder.md`, then send the final report with the run so far and `Next:` as the last line.

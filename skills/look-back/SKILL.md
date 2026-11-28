---
name: look-back
description: "Jack stage 6: looks back on the run, turns each agent mistake into a recorded pitfall the next run reads, proposes environment fixes, files decisions, terms, pages and follow-ups to the project's homes, writes summary.md and saves what later work needs to memory when claude-mem is present. Type /jack:look-back, or reach it through jack."
disable-model-invocation: true
---

# Look back

Goal: the next run goes better, and this run is remembered.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md` (Homes), `templates.md` (summary), `templates-project.md` (pitfalls, decision log, glossary and backlog entries) and `when-present.md` before step 1.

A run that reaches this stage is the owner's request for the look-back, including writing pitfalls and lessons. **Used alone**: look back on this session; write pitfalls and propose fixes, and skip `summary.md` when there is no run folder. Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

## What counts as a mistake

A **mistake** is anything the agent did that cost time or proof: a check that failed and was retried, a fact that turned out wrong, a guess with no ruling, a fix that broke something else, a long hunt for a file, a finding the per-ticket review missed and the whole-change review caught. Sources: the ticket files (`Loops:`, `Red:`, `Debug log:`, `Pitfall candidate:`, failing outputs, `Waiting on:`), `rulings.md`, the reviews, and this session's own history.

## The ladder

Each fix sits on one rung, weakest first: **hint** (a pointer in the project's entry file), **rule** (a line in the principles), **skill** (a step in a skill), **guard** (a check or test that fails loudly), **remove** (take away the cause). A mistake that repeats a pitfall or lesson already on record climbs one rung: the earlier fix did not hold.

Look for fixes in each area: finding things (a missing pointer), automated checks (a check that exists but is not wired in is itself the finding), review rules (a mechanical pattern belongs in a check, judgment calls in review), always-loaded rules (a line that belongs in a check, a skill or nowhere), tool cost (an expensive call with a cheaper path), no-ops (a line that changes nothing), and information access (a fact the agent could not reach).

## Steps

1. **List the mistakes.** Go through the sources above. For each, quote where it happened (ticket, file, command).
   Done when every mistake has a quote, or the list says none and names the sources read.

2. **Check for repeats.** Compare each mistake with `.jack/pitfalls.md` and, with the failure board present, its existing lessons.
   Done when each mistake is marked new or repeat, with the pitfall or lesson it repeats.

3. **Record pitfalls.** For each mistake made more than once, or that cost real time, add or extend an entry in `.jack/pitfalls.md` (template): a new `P<n>`, or a new `Seen:` line on the one it repeats, with a sharper Do instead. Ground and build read this file on every later run.
   Done when every qualifying mistake has its pitfall entry, or the summary says none qualified.

4. **Propose fixes.** For each recorded pitfall, name its rung on the ladder and the smallest change that fixes it, and what that change would remove. Propose, never apply: changes to hooks, settings, rules files or other projects need the owner's request. With the failure board present, record each new lesson with its `lesson` command (`when-present.md`), with the proposed fix in the lesson.
   Done when every pitfall from step 3 has a proposed fix with its rung.

5. **File to the homes.** Read `.jack/homes.md` and write each output to the path on its line (entry layouts in `templates-project.md`):
   - **Decision log:** one dated entry for each Locked line of `intent.md` and each `R<n>` still standing at the end of the run (not reversed by a later ruling), each linking the run folder.
   - **Glossary:** each term the run introduced or sharpened (in `intent.md`, the tickets or the code names), one definition per term with the synonyms to avoid. Search the glossary first: an existing term is sharpened in place, never duplicated.
   - **Pages:** each report page made for a person, in the Pages home, following its Pages rule ("Pages" in `when-present.md`).
   - **Backlog:** each undated follow-up the run found (deferred items worth doing, proposed fixes from step 4).
   - **Dated follow-ups:** follow "Calendar" in `when-present.md`: an event on the owner's own calendar with no invitees, or a dated backlog line.
   - **Revisit:** for a run that shipped a ticket (size-gate runs skip this), one dated follow-up to check whether the work was worth it: 30 days out for a tool or process change, 60 for something launched to people, 90 for a change of direction. It names what to look for, taken from the Goal and the Given up line of `intent.md`, and goes where dated follow-ups go.
   Done when every Locked line and standing ruling has its decision log entry, the revisit is filed or the run is exempt, every new or sharpened term has one glossary entry, and every follow-up has its calendar event or backlog line, each listed for `summary.md` under Filed or Dates.

6. **Write `summary.md`** from the template: shipped with proof and skills used, blocked and on whom, every ruling, unproven, deferred, lessons, what was filed and the dates, and where the code is. Link the tickets; do not copy them.
   Done when every heading is filled (or says none) and every `done` ticket appears with its `Proof:` line, and its `Skills used:` line when the ticket has one.

7. **Remember.** With claude-mem present, save with `save_memory`: the locked decisions from `intent.md`, rulings a later run should follow, and the new pitfalls. Without it, or if a save fails, say so in `summary.md`: the run folder and `.jack/pitfalls.md` are still the record.
   Done when the saves succeeded, or `summary.md` says why they did not.

8. **Close.** Mark the run finished on the plan page when present. Add one line to the backlog home in `.jack/homes.md` for each blocked ticket, linking the ticket file. Set `Stage: finished` and `Run: finished` in `state.md`, and set the run's line in `.jack/INDEX.md` to the end date and `finished: <n> done, <n> blocked`. Leave every run file in place.
   Done when `state.md` shows `Run: finished`, the index line shows `finished`, and each blocked ticket has its backlog line.

Done when pitfalls are recorded (or none qualified and `summary.md` says so), `summary.md` exists, `state.md` shows `Run: finished`, and the run's `.jack/INDEX.md` line shows `finished`.

# Update

Change a skill that exists: a correction, a lesson from a session, a new case, a renamed tool.

A one-line fix of wording (a typo, a clearer sentence, a corrected path) needs none of this: just edit the file, run `check lint`, and say so; when the skill has a proof file, add one dated line under its `## Changes`. Any change to what the skill does, however short, is an update, and so is a lesson that may belong in more than one skill.

"check" is the command named at the top of SKILL.md.

## Steps

1. **State each learning as one change.** "[skill] should [new behaviour] because [reason]. It now does [old behaviour]." A learning that cannot be said this way is not ready: ask for the session, the wrong output, or the correction it came from.
   Done when every learning is one sentence in that form.

2. **Sort each change, and name its version bump.**
   | Change | Example | Bump |
   |---|---|---|
   | Correction | The skill said the wrong thing and was corrected | PATCH if it only clarifies, MINOR if behaviour changes |
   | Validation | A choice that worked: write it in so it stays | PATCH |
   | New pattern or new case | Something the skill should have handled | MINOR |
   | Voice or tone | How its output reads | PATCH for the skill's own wording; MINOR when the skill's output changes |
   | Tool change | A different default tool or command | MINOR: the commands that run have changed. PATCH only for a renamed path or a corrected flag that runs the same thing |
   | Structure | A rename, a removed mode, a changed output format | MAJOR when callers break, else MINOR |
   Semver in one line: PATCH is wording with nothing the skill does or outputs changed, MINOR adds or changes behaviour without breaking a caller, MAJOR breaks one. One bump per skill per update, the largest that applies. A skill with no version starts at 0.1.0. Before 1.0 a breaking change may be a MINOR. When unsure, take the smaller bump. A reworded idea with no change in behaviour is no bump at all.
   Done when each change has a row and each skill one bump.

3. **Memory or skill?** Decide where each learning lives:
   - It is about how this one skill does its job: edit the skill.
   - It is a principle that holds across skills (a voice rule, a safety rule, a preference of the owner's): it goes in the rules or memory home the project names, and each skill it touches now gets a short pointer or line, not a copy of the essay.
   - Both: write the principle once in its home, then update the skills it applies to today.
   Saving to memory or a rules file is said in the report, with the path.
   Done when every learning has a home.

4. **Propagation: who else needs this?** One lesson rarely belongs to one skill. Three passes over the skills in reach:
   1. **Keyword:** `rg -il -L --no-ignore --hidden -g SKILL.md "<the lesson's key words>" <skill roots>`.
   2. **Meaning:** read each hit. Same job: high. A neighbouring job: medium. The word only happens to appear: skip.
   3. **No keyword:** skills that produce the same kind of output (text a person reads, a file in the same format, a call to the same tool) even when they never use the word.
   Then act by confidence: **high**, propose the exact edit; **medium**, name the skill and ask; **low**, mention it. Each skill is its own decision, never one batch approval. Skip a skill when its context differs, it documents an exception, or the rule would over-constrain it, and list it under "Considered, not changed" with the reason. A lesson that lands in three or more skills is a principle: go back to step 3.
   Done when every candidate skill is listed as changed, asked about, mentioned or skipped with its reason.

5. **Baseline for a change in behaviour.** A MINOR or MAJOR change gets "RED" in `test.md` first: run the task that showed the problem with the skill as it is now, and record what went wrong. The session that taught the lesson counts as the baseline when its wrong output can be quoted with its date. A PATCH (wording or a reference only) needs no new baseline: add one dated line under `## Changes` in the proof file saying what changed and that behaviour did not. The original Baseline, Green and Refute stay as they are; nothing replaces them.
   A skill with no proof file yet gets one when its behaviour changes: answer the four need questions from the learning (what failed is the session that taught it; what covers it is this skill, and why a patch beats a new skill). A PATCH to a skill with no proof file adds none.
   Done when the baseline is on file under a Need section with four answers, or the change is a PATCH with its Changes line (or no proof file to add one to).

6. **Edit.** Follow `craft.md`. Change only what the learning needs; the smallest edit that changes the behaviour. Bump the version where the skill keeps it (its frontmatter `metadata.version`, or the plugin's version files). One commit per skill, with the bump in the message: `<skill>: <what changed> (0.2.0 to 0.3.0, MINOR)`.
   Done when `check lint <skill folder>` exits 0 for each changed skill.

7. **Prove it.** GREEN in `test.md`: the task from step 5 run again with the edited skill. Every MINOR or MAJOR change then gets REFUTE on the changed part (one fresh helper); add the new task blocks to the proof file and a new `Review:` line with its findings and verdict under `## Refute`, keeping the old ones (a task run again keeps its name and adds a new `Run:` line and quote under both Baseline and Green). Then `check gate`. Calling a change in behaviour a PATCH to skip this is the failure this skill exists to stop.
   Done when the gate passes for each changed skill, or the report says which is a draft.

## Outside tools, when present

- **Ledger and catalog.** Present when `~/.jack-local/scripts/skill_audit.py` exists: after a change to a skill's files, refresh the catalog and index the way that project's rules say, and record a verdict with its `decide` command when the update came from a review.
- **Use records.** Present when the machine tracks skill use (`~/.agents/bin/skill-usage` exists): a skill nobody has loaded in months is a question for doctor mode, never a reason to skip its update.

Done when step 7's "Done when" holds and the report lists every skill changed, its bump, and every skill considered and not changed.

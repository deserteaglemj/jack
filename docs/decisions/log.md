# Decision log

## 2026-11-28: every Jack stage hands off to the next

- **Decision:** one shared "Next stage" rule in `run-folder.md`, named by every stage skill; a stage typed alone carries the run on (Ruling R1, still standing at the end of the run)
- **Why:** the interview and ground skills told the session to stop, and no stage named the next one.
- **Run:** [.jack/stage-handoff/](.jack/stage-handoff/) (rulings.md R1)

## 2026-11-28: check, debug and look-back used alone stay end points

- **Decision:** they have no next stage (Ruling R2, still standing at the end of the run)
- **Why:** they run on finished work and make no run.
- **Run:** [.jack/stage-handoff/](.jack/stage-handoff/) (rulings.md R2)

## 2026-11-28: no hook for stage handoff yet

- **Decision:** wording only; a per-prompt hook that re-injects the stage was not built (Ruling R3, still standing at the end of the run)
- **Why:** hooks change only when the owner asks for one.
- **Run:** [.jack/stage-handoff/](.jack/stage-handoff/) (rulings.md R3)

## 2026-11-28: a later message in a session with an active run belongs to that run

- **Decision:** go on at `Stage:` unless the owner says stop or asks for something else (Ruling R5, still standing at the end of the run)
- **Why:** it is the drift he reported.
- **Run:** [.jack/stage-handoff/](.jack/stage-handoff/) (rulings.md R5)

## 2026-11-28: the interview borrows three behaviours from decide

- **Decision:** hold the bar on vague answers, a Worth building first question, answers saved to the intent draft; the round layout stays (Locked: "I like the way both work", the owner; Ruling R1 and R4, still standing at the end of the run)
- **Why:** decide was stronger exactly where the interview had no rule.
- **Run:** [.jack/interview-decide-merge/](.jack/interview-decide-merge/) (intent.md Locked, rulings.md R1, R4)

## 2026-11-28: no gut-instinct-first question in the interview

- **Decision:** not added (Ruling R2, still standing at the end of the run)
- **Why:** it would slow "yes takes my pick" and change the graded round.
- **Run:** [.jack/interview-decide-merge/](.jack/interview-decide-merge/) (rulings.md R2)

## 2026-11-28: intents name what was given up; runs leave a revisit date

- **Decision:** a Given up line in `intent.md` and one dated Revisit per run in look-back, both filled without a question; size-gate runs skip both (Locked: "Yes, add both", the owner; Ruling R1, still standing at the end of the run)
- **Why:** they are the two parts of the decide skill that cost him no extra turns.
- **Run:** [.jack/intent-downside-revisit/](.jack/intent-downside-revisit/) (rulings.md R1)

## 2026-11-28: agent-reach is Jack's research skill, and every run searches outside

- **Decision:** the agent-reach skill moved into the plugin as `jack:research`, the one research skill on this Mac; the research step looks outside on every run through it (Locked: "take our existing agent reach skill that we built, make it Jack research ... search everywhere, including online, every single time ... our research skill for everything", the owner; Rulings R1, R3)
- **Why:** only a move leaves one research skill; the request says every single time.
- **Run:** [.jack/jack-research-skill/](.jack/jack-research-skill/) (rulings.md R1, R3)

## 2026-11-28: research inside a run is light and free

- **Decision:** at most 4 free search or fetch calls in the research step, 2 more per later unknown; a later stage's lookup follows its own recipe's cap; a run never starts a deep run or a paid call; findings are tagged lines, not a brief (Rulings R2, R6, R20)
- **Why:** both limits are the owner's own rules for agent-reach (paid calls need his yes; light mode caps at 4).
- **Run:** [.jack/jack-research-skill/](.jack/jack-research-skill/) (rulings.md R2, R6, R20)

## 2026-11-28: outside files name jack:research, or the repo path

- **Decision:** rules, guard, scripts and routers name `jack:research`, and `~/projects/jack/skills/research/` where a path is needed, never the versioned plugin cache path; the web guard accepts both the new and old names; the description is one short line; trial t10 skips `skills/research/` in its outside-path check; the content pack's own agent-reach copy is left (Rulings R4, R5, R7, R8, R11, R15, R17)
- **Why:** the installed path changes every release; the always-loaded description budget is 700 characters in total; `CLAUDE.md` had 2 bytes of budget left.
- **Run:** [.jack/jack-research-skill/](.jack/jack-research-skill/) (rulings.md)

## 2026-11-28: the interview path has one approval

- **Decision:** on the interview path the owner answers the question rounds, then approves once; the tickets stage asks nothing in any mode (Locked: "I'd like to consolidate it down to 1 approval", the owner, request of 2026-11-28; Ruling R1, R3)
- **Why:** he does not read the whole plan after the interview and wants to leave once the run starts.
- **Run:** [.jack/one-approval/](.jack/one-approval/) (intent.md Locked; rulings.md R1, R3)

## 2026-11-28: the approval shows a short card, never the whole intent

- **Decision:** the one approval is an approval card of 12 lines at most (what he gets, how it is proven, decisions still his with a pick, what was chosen for him, what will wait on him, what is left out); one "yes" approves and takes every pick; builder-check questions that are his ride on the card (Locked: "one clear, like key information I need to know", the owner; Rulings R2, R7, R8)
- **Why:** a compact decision packet read in under a minute is what gets read; the full intent stays one path away.
- **Run:** [.jack/one-approval/](.jack/one-approval/) (rulings.md R2, R7, R8)

## 2026-11-28: ticket approval line on the interview path

- **Decision:** `Tickets approved: <date> by the owner (one approval)`; `self-checked` when tickets is used alone with no approved intent; a rebuilt interview run goes on at the tickets stage (Rulings R6, R8)
- **Why:** keeps the hard gate, the rebuild and the m17 fixture reading the line as before.
- **Run:** [.jack/one-approval/](.jack/one-approval/) (rulings.md R6, R8)

## 2026-11-28: one-approval release and its unpaid proof

- **Decision:** released as 0.3.1 by the project flow, with the whole-change review before the push; the paid eval m01-interview was not run (Rulings R4, R5, R9)
- **Why:** release precedent from the research-skill run; a paid run with no budget is a real stop.
- **Run:** [.jack/one-approval/](.jack/one-approval/) (rulings.md R4, R5, R9)

## 2026-11-28: every run searches the whole skill inventory

- **Decision:** the search covers the whole skill inventory, finds the skills that help decide the plan (and reads them) and the skills that help do it, and the plan uses them (Locked: the owner, "it digs through all my entire skill inventory ... so that it uses them within the plan")
- **Why:** his skills hold knowledge that runs were not using at the right time.
- **Run:** [.jack/skill-inventory/](.jack/skill-inventory/) (intent.md Locked)

## 2026-11-28: where the skill search lives and how the plan carries it

- **Decision:** step 4 of the shared research step, before Approaches; S lines with a path in research.md; a `**Skills:**` line on each ticket; build loads, check writes `Skills used:`; the Final report keeps seven parts (Rulings R1, R3, R5, R6, R8)
- **Why:** every mode passes the research step before the plan exists, and a path lets any helper load a skill its session does not list.
- **Run:** [.jack/skill-inventory/](.jack/skill-inventory/) (rulings.md R1, R3, R5, R6, R8)

## 2026-11-28: skill search caps and the 0.3.2 release

- **Decision:** at most 5 needs, 3 skills read in full, 3 top-up searches at the tickets stage; released as a patch, 0.3.2, by the project flow with the whole-change review before the push; no paid eval run (Rulings R2, R4, R7, R9, R12)
- **Why:** keeps small runs light; release precedent from the research-skill and one-approval runs.
- **Run:** [.jack/skill-inventory/](.jack/skill-inventory/) (rulings.md R2, R4, R7, R9, R12)

## 2026-11-28: the stage hook is judged with the two hook skills before it changes

- **Decision:** use `create-hook` (the author's own) and `hook-development` (plugin-dev) to judge the hook, then build it better (Locked: "Let's use them to judge the hook that we have so far and build it better", the owner, chat)
- **Why:** they are the house rules for hooks and were missed on the first build.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (intent.md Locked)

## 2026-11-28: the stage hook stays advisory

- **Decision:** it never blocks, never writes a file, and uses the standard library only (Locked: run-folder.md "Hook"; the 0.2.4 brief)
- **Why:** a reminder must never get in a session's way.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (intent.md Locked)

## 2026-11-28: the per-prompt reminder is for the session in the run

- **Decision:** the per-prompt line is sent only for a run whose folder path appears in the last 64 MB of the session's transcript, not counting the way INDEX.md, the decision log and the backlog cite a run; any doubt sends the line; the session-start list is worded as project data (Rulings R1, R5, R7, R8, R10, still standing at the end of the run)
- **Why:** 23 of 38 reminders in one day went to sessions that had never touched the run.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R1, R5, R7, R8, R10)

## 2026-11-28: `JACK_STAGE_HOOK=off` switches the hook off

- **Decision:** only the value `off`, in any letter case (Ruling R7, still standing at the end of the run)
- **Why:** create-hook asks for a way out; one documented value is enough.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R7)

## 2026-11-28: the hook also runs in unattended sessions

- **Decision:** no interactive-only switch (Ruling R3, still standing at the end of the run)
- **Why:** it denies nothing, and an unattended run is where drift costs most.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R3)

## 2026-11-28: plugin-dev's hook scripts are not part of Jack's tests

- **Decision:** `claude plugin validate .` stays the schema check (Ruling R4, still standing at the end of the run)
- **Why:** its validator rejects the wrapper format and its linter is for bash.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R4)

## 2026-11-28: runs at different stages share one skill pointer

- **Decision:** the session-start text shows `<that run's Stage>` in the path when listed runs differ (Ruling R9, still standing at the end of the run)
- **Why:** one pointer per run would not fit the 1,200 character cap.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R9)

## 2026-11-28: the hook hardening was built in the session's own worktree

- **Decision:** branch `ClaudeCode/jack-stage-hook-7c5f1e`, no `jack/<slug>` worktree (Ruling R2, still standing at the end of the run)
- **Why:** the session already owned an isolated worktree.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R2)

## 2026-11-28: the hook verdict is not kept in the repo

- **Decision:** it lives in the run's `summary.md` and the final report; the changelog says only what changed (Ruling R6, still standing at the end of the run)
- **Why:** the changelog is a release record.
- **Run:** [.jack/stage-hook-hardening/](.jack/stage-hook-hardening/) (rulings.md R6)

## 2026-11-28: Skill Scout is the one skill picker

- **Decision:** improve Skill Scout and have Jack reference it instead of a separate picker in Jack; Jack uses it in depth in whatever step makes the plan (Locked: the owner, "instead of building a separate system, just improve the Skills Scout system and then just reference [it]")
- **Why:** one system to improve and measure; Jack's own judging duplicated it.
- **Run:** [.jack/scout-in-plan/](.jack/scout-in-plan/) (intent.md Locked)

## 2026-11-28: plan mode, and the per-prompt router left alone

- **Decision:** Skill Scout gains `jev_route.py --plan` (needs and context in, up to three judged skills per need out); research step 4 and every ticket call it; the per-prompt pick rule is not retuned without a benchmark (Rulings R1, R5, R6, R7, R8)
- **Why:** labels show two or more acceptable skills on 55 of 119 prompts, and judging with the skill's body beat description-only fit 41 to 17.
- **Run:** [.jack/scout-in-plan/](.jack/scout-in-plan/) (rulings.md R1, R5 to R8; research.md F4, F5)

## 2026-11-28: Jack has a hook skill, `jack:hooker`

- **Decision:** one skill in the Jack plugin for making, changing and judging Claude Code hooks: seven steps each ending on a check, sample payloads, a small Python test runner and two templates (Locked: "give me the proposed one that you can make called Jack Hooker", "Yes, build it", the owner, chat)
- **Why:** five hook skills were graded and none covered the whole job; this project's own hook was built without one and misfired.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (intent.md Locked)

## 2026-11-28: Hooker is a workflow with tools, not a reference

- **Decision:** it holds no event reference; step 2 reads the live official reference, saved to the scratch folder, through the runner's `section` command (Rulings R1, R4, still standing at the end of the run)
- **Why:** the reference has 45 events and changes; the one skill that embedded it shipped a broken validator.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R1, R4)

## 2026-11-28: Hooker is typed or named by path

- **Decision:** `disable-model-invocation: true`; the router and a ticket's Skills line name `skills/hooker/SKILL.md` (Ruling R5, still standing at the end of the run)
- **Why:** always-loaded descriptions are capped at 700 characters in total.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R5)

## 2026-11-28: the hook test runner reads outcomes from the official exit-code table

- **Decision:** exit 2 blocks only on events that can block (a dated list in the script); one valid JSON object decides whatever the exit code, other than 2; unparseable JSON and a non-zero exit with plain text are errors; the empty and broken payloads must end in time with exit 0 or 2 (Rulings R7, R13, still standing; R13 corrected R6)
- **Why:** the runner is only worth having if it reads a hook the way Claude Code does.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R7, R13)

## 2026-11-28: cases files and the two templates

- **Decision:** `run` takes `--cases <file.json>` or payload pairs; `guard.py` is a PreToolUse Bash gate with a made-up `deploy --prod` rule that splits the line as a shell does; `advisory.py` is a UserPromptSubmit hook adding one cleaned line from a marker file; each has an `OFF_SWITCH` constant (Rulings R8, R10, R11, R13, still standing)
- **Why:** a cases file can set the environment per case; a made-up command cannot be mistaken for a rule to keep.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R8, R10, R11, R13)

## 2026-11-28: Hooker's proof is one cold walkthrough, not a scored eval

- **Decision:** one in-session helper followed the skill twice; its files are kept in `skills/hooker/evals/walkthrough/` (Ruling R9, still standing at the end of the run)
- **Why:** paid evals need a budget; the walkthrough found ten gaps, all fixed.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R9)

## 2026-11-28: Hooker was released as 0.3.5 by the project flow

- **Decision:** built on `jack/jack-hooker` in the session's worktree, merged into main, pushed, installed copy refreshed; 0.3.5 because main took 0.3.4 during review (Rulings R2, R3, R14, still standing)
- **Why:** release precedent from earlier runs, and the owner asked for the same steps for the hook an hour before.
- **Run:** [.jack/jack-hooker/](.jack/jack-hooker/) (rulings.md R2, R3, R14)

## 2026-11-28: the stage hook was judged and rebuilt with `jack:hooker`

- **Decision:** Hooker's judge job (steps 1 to 5) ran against the hook, then steps 3 to 7 rebuilt it (Locked: "use jack:hooker to judge and rebuild the Jack stage hook", the owner, chat)
- **Why:** it is the skill built for this, and the hook predates it.
- **Run:** [.jack/stage-hook-rebuild/](.jack/stage-hook-rebuild/) (intent.md Locked)

## 2026-11-28: the per-prompt reminder goes to the session that last wrote state.md

- **Decision:** a session owns a run when its transcript holds a tool call naming `.jack/<folder>` stamped from 60 s before to 5 s after `state.md` was last modified; any tool counts; only the session's own transcript; the last 64 MB and 400 lines; no readable transcript sends the line. This replaces the mention rule of 0.3.3 (Rulings R1, R4, R5, still standing at the end of the run)
- **Why:** the recount found 11 of 31 lines still going to a session that had only read the run; the new rule picked exactly one session for each of 8 real runs.
- **Run:** [.jack/stage-hook-rebuild/](.jack/stage-hook-rebuild/) (rulings.md R1, R4, R5)

## 2026-11-28: the drift base rate is not measured

- **Decision:** the hook stays on the owner's request; the measured number is the misfire rate (Ruling R3, still standing at the end of the run)
- **Why:** drift leaves no mark a script can count.
- **Run:** [.jack/stage-hook-rebuild/](.jack/stage-hook-rebuild/) (rulings.md R3)

## 2026-11-28: the hook rebuild was released as 0.3.6 by the project flow

- **Decision:** branch `jack/stage-hook-rebuild`, merged into main, pushed, installed copy refreshed (Ruling R2, still standing at the end of the run)
- **Why:** precedent from the two runs before it.
- **Run:** [.jack/stage-hook-rebuild/](.jack/stage-hook-rebuild/) (rulings.md R2)

## 2026-11-28: Jack has a skill-authoring skill, jack:skilly

- **Decision:** the merged skill-authoring skill is built inside the Jack plugin under the name skilly, with a lean SKILL.md and depth in `references/` and a script (Locked: "I'm gonna go with the name jack:skilly", the owner, and his handoff's Goal and Blueprint)
- **Why:** the owner asked for one skill that holds the best part of five audited skill-authoring skills.
- **Run:** [.jack/skilly/](.jack/skilly/) (intent.md Locked)

## 2026-11-28: Skilly's modes, gates and proof come from the handoff's blueprint

- **Decision:** five modes (create, adapt, update, test, doctor); hard gates (need, duplicates, a failing baseline first, security greps, licence); proof before shipping (with and without, REFUTE review, the optional trigger loop); SkillForge's installers are never run (Locked: handoff Blueprint 1, 2, 4 and its vetting caution)
- **Why:** each item is the top-scoring part of one audited source.
- **Run:** [.jack/skilly/](.jack/skilly/) (intent.md Locked)

## 2026-11-28: Skilly is a small checker of our own, not a port of SkillForge's scripts

- **Decision:** `scripts/skilly_check.py` (lint, vet, doctor, gate) re-implements the checks that carry weight; nothing is copied from any source and every source is attributed (Rulings R1, R7, R14, R17, still standing)
- **Why:** SkillForge's crowns are written procedures; its scripts cost about 5,000 lines, fail Jack's own skills and do not enforce the baseline gate.
- **Run:** [.jack/skilly/](.jack/skilly/) (rulings.md R1, R7, R14, R17)

## 2026-11-28: Skilly is typed only, and harness-authoring hands skill work to it

- **Decision:** `disable-model-invocation: true`; harness-authoring keeps its triggers and all its recipes and points at skilly's file when present; no duplicate trigger (Locked: handoff Single-owner rule and trial t10's 700-character budget; Rulings R2, R3)
- **Why:** the always-loaded description budget is spent, and one owner per trigger.
- **Run:** [.jack/skilly/](.jack/skilly/) (intent.md Locked; rulings.md R2, R3)

## 2026-11-28: Every skill made with skilly keeps a proof file that a command checks

- **Decision:** `<skill>/evals/proof.md` holds Need, Baseline, Green and Refute (Vet for an adapted skill); `skilly_check.py gate` checks its shape, order and dates; no exemption replaces a baseline; a description holds triggers only; no licence means stop (Rulings R4, R5, still standing; R4(b)'s exemption line was replaced by a Changes line during review)
- **Why:** every source states the baseline gate and none enforces it.
- **Run:** [.jack/skilly/](.jack/skilly/) (rulings.md R4, R5)

## 2026-11-28: Skilly was built by its own rule

- **Decision:** the baseline was taken by fresh helpers on this Mac as it is, told nothing, before any skilly file; helpers inside the session are not a paid run; a baseline that will not fail is reported, not tuned; the adversarial review stopped at four rounds (Rulings R6, R9, R10, R11, R15, R18, still standing; Locked: a paid model run needs its cost and the owner's yes)
- **Why:** no skill without a failing test first, applied to the skill that says so.
- **Run:** [.jack/skilly/](.jack/skilly/) (rulings.md R6, R9, R10, R11, R15, R18)

## 2026-11-28: Skilly was released as 0.4.0 by the project flow

- **Decision:** built on `jack/skilly` in a worktree inside the repo, rebased twice, merged into main, pushed, installed copy refreshed; twelve skills and trial t13 because main gained hooker and t12 mid-run; the whole-change review ran before the push (Locked: the ask-jack release flow and the worktree rule; Rulings R8, R12, R13, R16)
- **Why:** release precedent, and a new skill is a minor version.
- **Run:** [.jack/skilly/](.jack/skilly/) (rulings.md R8, R12, R13, R16)

## 2026-11-28: Skill Scout moves into Jack as jack:scout, with no Jev

- **Decision:** everything moves under jack:scout, engine and hooks; no separate project; no Jev; the other Jack skills call it; it starts by itself on "which skill"; typed alone it asks at most one question, loads the best skill and lists two runners-up (Locked: the owner, 2026-11-28, "let's just move it all under Jack Scout and develop it", "we're not going to use Jev anymore", round 2 "Yes")
- **Why:** one picker to improve, inside the tool that runs his work.
- **Run:** [.jack/jack-scout/](.jack/jack-scout/) (intent.md Locked)

## 2026-11-28: jack:scout is self-contained, with a paid judge when a key is present

- **Decision:** "build as much within the plugin as you can so it can be a plugin that anybody can install and everything works"; "paid judges via api yes" (Locked: the owner). So: a new standard-library engine with keyword search and a self-refreshing cache, and one Claude API call per need when `ANTHROPIC_API_KEY` is set (Rulings R7, R8, R14, R15, R17)
- **Why:** the old engine needed another project, a search service and a 71 MB index; the judge reading the candidates' text is where the old data showed the gain.
- **Run:** [.jack/jack-scout/](.jack/jack-scout/) (rulings.md R7, R8, R14, R15, R17)

## 2026-11-28: one light hook, old hooks retired, outside callers left

- **Decision:** the plugin registers one advisory per-prompt hook that never calls the API; the old router, gate and stop-check entries are removed from the user settings; other projects callers are listed, not edited (Rulings R6, R10, R13, R18)
- **Why:** the gate forced a 148,000-token scout on one prompt; another session has uncommitted work in another project.
- **Run:** [.jack/jack-scout/](.jack/jack-scout/) (rulings.md R6, R10, R13, R18)

## 2026-11-28: the stage hook refuses a stop mid-run, once

- **Decision:** on `Stop` the stage hook refuses the stop once when this session's active run has stages left and nothing in the background; after approval whatever the message ends on, in the interview only a message ending on its stage line with no question for the owner. It reverses "the stage hook stays advisory" (2026-11-28) for `Stop` only; the other two events stay advisory (Rulings R19 to R25)
- **Why:** the owner asked for a guard on 2026-11-28 ("refuse once when this session's run has stages left and nothing in the background"), and real runs dropped mid-run: the owner ended up typing the next stage himself. The 2026-11-28 replay has not yet caught one after approval (every turn end it saw there had work in the background).
- **Reverse it if:** a live session shows it refusing fair stops the off switch and the second stop do not cover, or Claude Code gives a native way to keep a turn going; then drop the `Stop` entry in `hooks/hooks.json`.
- **Run:** [.jack/stage-chain-guard/](.jack/stage-chain-guard/) (rulings.md R19 to R25)

## 2026-11-28: a yes to the last question round starts ground when nothing is open

- **Decision:** the owner approved it in the interview of this run. The approval card is shown for reading; a yes with a change, an open decision, a needs-your-answer line or a stop still waits on it.
- **Cost if wrong:** he no longer gets a pause before the build in that case. Reverse by restoring interview step 7.
- **Run:** `.jack/stage-chain-guard/`


## 2026-11-28: jack:tester is the one home for how to build a check

- **Decision:** the owner asked for a reference for building tests and checks, as a new skill. Built first (R1), adapted from MIT sources only, others read for ideas (R4, R10, R16), typed only (R15); tickets, build and check must load it (R9).
- **Cost if wrong:** one more skill to keep in step with the others.
- **Run:** `.jack/stage-chain-guard/`


## 2026-11-28: 0.5.0 stays local until the owner has tried it

- **Decision:** free proof only, no paid live trial; no public push until he says so (ticket 06).
- **Cost if wrong:** whether a live model keeps going stays unproven.
- **Run:** `.jack/stage-chain-guard/`


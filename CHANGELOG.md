# Changelog

## 0.1.0 (2026-11-27)

- First version. Eight skills: `jack` (entry), `auto`, `interview`, `ground`, `tickets`, `build`, `check`, `look-back`.
- Converted from the reviewed `plan-and-build` skill, keeping its rules, and added the ideas of six planning systems (credited in `README.md`): the unattended auto path with a rulings ledger, real stops as blocked tickets, the builder check, finding routes, per-ticket review, converge, principles, pitfalls and the run folder under `.jack/`.
- Shared reference in `skills/jack/references/`: run folder, templates, rulings and stops, optional tools.
- Eval cases and shell trials, one or more per measure (`tests/README.md`).

## 0.1.1 (2026-11-27)

- After a fresh review and three test rounds: jack starts on any request that names it; no stage is optional; a run never ends on a question or offer; finished tickets are re-checked for a real Proof line; without a shell a command-needing ticket is blocked, not done; two or more ready code tickets always get one helper each.
- Tests tightened (see `tests/README.md`).

## 0.2.0 (2026-11-27)

- Project homes: a first run writes `.jack/homes.md`, `.jack/INDEX.md` and `.jack/pitfalls.md`, finds or creates the decision log, glossary, pages folder and backlog, and puts `.jack/` in `.gitignore`. Plans stay local and are never deleted.
- Research first: `research.md` (unknowns, dated sources, prior art, approaches, a pick) is written before the intent in every mode.
- Pick challenge: a fresh helper argues for the other option on every interview pick and every costly ruling.
- New skill `debug`: root cause first, a test on the faulty function, then the fix. The check stage calls it on a second identical failure.
- Map path for huge or foggy work: decision tickets settled one at a time, with a page drawn by `scripts/jack_page.py`.
- Failure paths: a failed helper is retried once, then the main session does the job; a missing or damaged `state.md` is rebuilt from the tickets.
- Tie-ins: decisions, terms, pages and follow-ups are filed to their homes at look-back; calendar, security review and Context Mode rules.
- Tests: 16 eval cases and 7 trials; the scorer reads only raw results.

## 0.2.1 (2026-11-28)

- Every stage hands off. A stage skill typed by itself (`/jack:interview`, `/jack:ground`, `/jack:tickets`, `/jack:build`) no longer stops after its own steps: it goes on through every later stage to look-back and the Final report. The interview and ground skills used to say "stop after step N", and ground, tickets and check named no next skill.
- New "Next stage" rule in `run-folder.md`: the next stage is the first one whose output the run folder lacks, read and followed in the same turn; a reply or approval from the owner carries the run on instead of ending it; the run waits for him in three places only.
- t10 now checks that `run-folder.md` holds the rule and that interview, ground, tickets, build and check each name it, with a self-test loophole case.
- Not run: the model-backed eval cases and trials (cost). Known limit: this is wording; no hook re-injects the stage each turn.

## 0.2.2 (2026-11-28)

- Jack starts by itself. The `jack` skill's description now covers any request to build, add, change, fix or ship something that takes more than a couple of edits, even when the request never says jack, plus debugging a failure. Questions, lookups and one-line edits stay outside it. The stage skills stay typed-only: the entry skill picks the path and "Next stage" carries the run.
- Not proven by a model run: no eval case yet checks that an unnamed request fires the skill.

## 0.2.3 (2026-11-28)

- The interview borrows three things from the `decide` skill, with its round layout unchanged. Hold the bar: a vague answer gets two pushes with sharper candidates, then is recorded verbatim as `(unanswered)` and the pick becomes a ruling. Worth building: when the request and research do not settle it, round 1 opens by asking whether to build this now, with what already exists and what it displaces; "no" closes the run as not built. Answers are saved: `intent.md` starts as a draft at the first round and takes each answer as it arrives.
- A pure go/no-go with nothing to build is pointed at `/decide` when that skill is present.
- Not run: eval m01 (model cost).

## 0.2.4 (2026-11-28)

- One hook, so a session does not drift off an open run between turns or after compaction: `scripts/jack_stage_hook.py` on `SessionStart` (startup, resume, clear, compact) lists active and paused runs with their stage and next action; on `UserPromptSubmit` it adds one line per active run. Advisory only: blocks nothing, writes nothing, silent with no open run.
- New no-model trial `t11-stage-hook`.
- Not run: any model run showing that a session follows the reminder (model cost).

## 0.2.5 (2026-11-28)

- Jack says where the run is. The hook's session-start and per-prompt text now list the stages done, the stage now and the stages left, and a new "Say where the run is" rule ends every reply during a run with that stage line. A stage skill used alone on finished work (check, debug, look-back) ends its report by naming the Jack skill that fits what is left.
- Not run: any model-backed case; no live session has shown the hook's text yet.

## 0.2.6 (2026-11-28)

- Two more pieces from the `decide` skill, with no new question to the owner. The intent has a **Given up** line: the best alternative not chosen and the downside accepted, filled from `research.md` and the challenges. Look-back files one dated **Revisit** per run that shipped a ticket (30, 60 or 90 days by kind of change), through the existing dated follow-up path. Size-gate runs skip both.
- Not run: any model-backed case.

## 0.3.0 (2026-11-28)

- New skill `research` (`jack:research`): the agent-reach skill moved into the plugin as Jack's research skill, the one research skill on this Mac. Its 23 reference files came with it; the upstream channel reference left SKILL.md for `references/channels.md`, and its eval cases are in `tests/research-evals/`. The `agent-reach` command and scripts keep their names.
- The research step now looks outside on every run, in every mode: one standing question (the best current way to do the work, and whether someone has done it), plus each outside unknown, in at most 4 free calls through `jack:research`. A run never starts a deep run or a paid call. With no web tool the `web not available: local sources only` form is unchanged.
- Trial t10 counts ten skills and skips `skills/research/` in its outside-path check.
- Not tested: a run with a live web tool (the eval cases have none), and whether 4 calls is enough for a large plan.

## 0.3.1 (2026-11-28)

- **One approval.** On the interview path the owner answers the question rounds, then approves once, on a short approval card (12 lines at most: what he gets, how it is proven, any decision still his with a pick, what was chosen for him, what will wait on him, what is left out). The whole `intent.md` is never pasted. One "yes" approves and takes every pick.
- The builder check's questions that are his ride on that card instead of a round of their own, and their picks go through the pick challenge.
- The tickets stage asks nothing in any mode; in interview mode it records `Tickets approved: <date> by the owner (one approval)`.
- Given up: he no longer sees the ticket list before the build. Not proven by a model run: eval m01-interview was not rerun (paid).

## 0.3.2 (2026-11-28)

- **Skill inventory.** Every run, in every mode, now searches the whole skill inventory before the plan is written (step 4 of `research-step.md`): it lists the run's needs (at most 5), searches once per need, reads in full the skills that help decide (at most 3), and writes the chosen skills as `S<n>` lines under a new `## Skills` heading in `research.md`, each with its path.
- Each ticket carries a `**Skills:**` line. The tickets stage fills it from the `S<n>` lines and searches up to 3 more times for a ticket no line covers. Build loads those skills before the ticket's work, check writes `Skills used:` beside `Proof:`, and the summary and Final report show it. Reviewers load the skills marked for check.
- `when-present.md` has a "Skill inventory" entry: the skill search when one is present (the skill-scout index), else the session's skill list and the project's routers.
- Given up: a separate `jack:skills` skill that could be typed alone; the search happens only inside a run.
- Not proven by a model run: no eval or model trial was run on the new step (paid). Eval fixtures m16 and m17 still hold five-heading `research.md` files and tickets with no Skills line, which the skills read as "none".

## 0.3.3 (2026-11-28)

- The stage hook no longer steers a session onto another session's run. The per-prompt line is sent only for a run whose folder path appears in the session's transcript (its last 64 MB; the way `.jack/INDEX.md`, the decision log and the backlog cite a run does not count), and the session-start list says its runs are project data that may belong to another session.
- `JACK_STAGE_HOOK=off` in the environment switches the hook off.
- The project router sends hook work to the `create-hook` (the author's own) and `hook-development` (plugin-dev) skills first.
- Not run: any model run showing that a session follows the reminder (model cost).

## 0.3.4 (2026-11-28)

- **One picker.** Jack no longer searches and judges skills itself. Step 4 of the research step and the tickets stage call Skill Scout's new plan mode (`jev_route.py --plan`): needs and context in, up to three judged skills per need out, each with its path and fit. `S<n>` lines carry the fit.
- The tickets stage asks Scout once per ticket (title and What to build as the need, the intent's Goal and the ticket's pass criteria as the context), so every ticket's `**Skills:**` line comes from Scout. The cap of 3 top-up searches is gone.
- Without Skill Scout, or when its command fails or prints no `needs` list, the session's skill list and the project's routers stand in.
- Given up: retuning the per-prompt router in the same change. Not proven by a model run: no eval or model trial of the new wording (paid).

## 0.3.5 (2026-11-28)

- **Hooker.** New skill `hooker` (`/jack:hooker`), the eleventh: makes, changes or judges a Claude Code hook in seven steps, each ending on a check: earn it with a base rate and the lowest rung that works, read the current spec, write a spec card of must-fire, must-pass and near-miss cases, pick the failure policy by kind (advisory or gate), test before wiring, wire and validate, prove it live and recount a day later. Built from five graded hook skills (credited in `README.md`); it holds no event reference and reads the live spec instead.
- New script `scripts/jack_hook_test.py`: `run` feeds a hook command sample payloads and compares each outcome (silent, context, deny, allow, ask, block) with the case, always adds an empty and a broken payload, and fails over a speed budget; `section` prints one part of a saved copy of the official reference.
- Ships five sample payloads and two template hooks (`advisory.py`, `guard.py`) with cases files.
- New no-model trial `t12-hooker`; this plugin's own stage hook passes its cases through the runner. t10 counts eleven skills.
- The project router sends hook work to `jack:hooker` first.
- Not proven by a model eval: one cold walkthrough by a fresh helper (`skills/hooker/evals/walkthrough.md`), no scored runs (paid).

## 0.3.6 (2026-11-28)

- **The stage hook, judged and rebuilt with `jack:hooker`.** The recount showed the first filter (the transcript mentions the run folder) still sent 11 of 31 per-prompt lines to a session that had only read or cited the run; before any filter it was 93 of 121. The per-prompt line now goes to the session that last wrote the run's `state.md`: its transcript holds a tool call naming the run folder, stamped when the file was last modified. Replayed on two days of real transcripts, each of 8 runs has exactly one such session.
- The session-start list also fires for a forked session.
- The hook has a spec card and cases in `tests/hooker/`, and its header states its whole failure policy. Trial t12 builds the transcripts at test time.
- Given up: an owner line in `state.md`. Accepted: the rule leans on two undocumented transcript details (a time stamp per line, tool calls marked as such); a session that hands every write of a run to helpers, or writes `state.md` through a relative path after a `cd`, gets no per-prompt line.
- Not measured: how often a session drifts off its run. Not run: a model eval (paid).

## 0.4.0 (2026-11-28)

- New skill `skilly` (`jack:skilly`): the skill-authoring skill. Five modes (create, adapt, update, test, doctor), each a reference file. Hard gates: the four-question need gate, a duplicate search with the nearest skills read, a failing baseline before any skill text, vetting (three greps, ten red flags, a licence gate), and a proof file. Written fresh from five audited sources (SkillForge, harness-authoring, skill-creator, skillify, writing-skills); nothing copied; commits and licences in `skills/skilly/references/attribution.md`.
- New script `scripts/skilly_check.py` (standard library only): `lint` one skill, `vet` a folder before adopting it (hit text is never printed), `doctor` many skills (colliding descriptions, duplicate names, stale paths), `gate` a skill's `evals/proof.md` (need, quoted baseline, the same tasks passing, a REFUTE verdict; for an adapted skill its vetting and attribution). 111 self-test cases. It checks shape, order, dates and known patterns; it cannot check that a quote in a proof file is true.
- Typed only (`disable-model-invocation: true`): the always-loaded description budget is spent, and harness-authoring keeps the triggers and hands skill work over.
- New no-model trial `t13-skilly`. t10 counts twelve skills.
- Proof: two skill-authoring tasks run without skilly shipped untested, one of them adapting a GPL skill; the same tasks with skilly passed every gate (create) and stopped at the licence gate (adapt). `skills/skilly/evals/proof.md`.
- Given up: SkillForge's own scripts and tests are not ported. Not proven: update mode, doctor mode and the dry run were not exercised by a helper; no paid trigger loop or with-and-without trial was run on skilly.

## 0.4.1 (2026-11-28)

- **`jack:scout`, the thirteenth skill.** Skill Scout now lives in the plugin and needs nothing else installed. Typed (`/jack:scout`) or started by "which skill should I use", it takes the job from the conversation, asks at most one question when the job is unclear, picks from every skill on the machine, loads the best one and lists two runners-up. Every Jack skill calls it: research step 4, the tickets stage once per ticket, and each skill used alone at its start.
- **The engine** is `scripts/scout/scout.py`, standard library only: it scans your skills, the project's and every installed plugin's (plugins switched off are skipped), searches by keyword, and keeps a small per-project cache in `~/.cache/jack-scout/` that it refreshes by file times. No index, no service, no other project.
- **A paid judge when you have a key.** With `ANTHROPIC_API_KEY` in the environment, `plan` asks the Claude API (a Haiku model; `JACK_SCOUT_MODEL` overrides) which of the top 10 candidates fit each need, and returns those with a fit of 0.4 or more. The key is read at call time and sent only in the request header. `JACK_SCOUT_JUDGE=off` turns the judge off; any failure falls back to the search order. Without a key the session reads the candidates itself.
- **One per-prompt hook** from the plugin's `hooks/hooks.json`: one line naming the three closest skills, no API call, silent on short prompts and in subagents, about 25 ms. `JACK_SCOUT=off` silences it. The old skill-scout hooks (router, gate, stop check) are no longer needed.
- Jev is gone from Jack. The description cap in t10 is 800 characters (was 700) to make room for scout's trigger.
- Proof: two pick-a-skill tasks took 416 and 299 seconds and about 160,000 tokens each by hand; with the skill, 30 and 39 seconds, same picks. Tests: 29 engine tests, 9 hook cases, both in trial t11.
- Given up: the old engine's vector search (better recall than keywords when no judge is present). Not proven: the judge against the live API (no key in the build session), and no paid model eval.

## 0.4.2 (2026-11-28)

- **`jack:offer`, the fourteenth skill.** Merges `/offers` (build playbooks and six-component anatomy) with `hormozi-offer-review` (source-bounded audit, worksheet, owner-approval gates and Pass/Fail/Unproven) inside Jack, typed only (`disable-model-invocation: true`, `/jack:offer build|audit|stuck`).
- **Truth gates and excuses table.** Every new bonus, guarantee, urgency line, price or support promise stays a `Proposal, needs owner` with brackets for what the owner must supply. Drops the uncited 10-40% lift range, 1-10 lever scores and "~2x churn" claim; only the user's own assumptions may be compounded.
- **References.** Ties into `marketing-psychology` by path pointer in `references/psychology.md` (not merged), adds `references/legal.md` (FTC dark-patterns, guarantees and 16 CFR Part 465 notes, tagged `[cited]`), `references/handoffs.md`, `references/audit.md`, `references/worksheet.md`, `references/sources.md`, `references/proposals.md` and `references/validation.md`.
- **Evals and trial.** Retuned `~/.claude/skills/offers/evals/evals.json` and added `skills/offer/evals/evals.json` (5 cases) plus `evals/o01..o05` for `claude plugin eval` and no-model trial `t14-offer`. t10 counts fourteen skills.
- **Given up:** a single shared copy of the offer references (copied into `skills/offer/references/` so Jack is self-contained; `~/.claude/skills/offers` and `hormozi-offer-review` stay in place until the owner retires them). **Not proven:** paid `claude plugin eval` runs on `o01..o05` (metered, waiting on the owner).


## 0.5.0 (2026-11-28)

- **The stages chain with one yes fewer.** When the owner's "yes" to the last question round leaves nothing for him to decide and no stop needs him, the interview shows the approval card for reading and starts ground in the same turn. A yes that carries a change, an open decision, a needs-your-answer line or a stop still waits on the card. Why: in real runs the second yes was where the owner ended up typing the next stage himself.
- **A guard when a turn ends.** `scripts/jack_stage_hook.py` now also runs on `Stop`. It refuses the stop once when the session that owns an active run has stages left and nothing in the background, and names the stage and the next action. From ground to look-back nothing waits on the owner, so it refuses whatever the message ends on (a question, an offer, footers, no stage line), unless it is a Final report; in the interview it refuses only a message that ends on the interview stage line and is not a question round, an approval card or a question with a **Next:** line. It lets the stop through on a paused or fully blocked run, a ticket table it cannot read at build, check or look-back, a second stop, and any doubt; the refusal says that a turn the owner redirected passes when it ends again. `JACK_STAGE_HOOK=off` switches it off. Replayed over 671 real turn ends in 36 session files it refused none: every one of the 105 turn ends seen after approval had a helper or command in the background, so it has not yet been seen catching a real drop.
- **`jack:tester`, the fifteenth skill.** One method for a test or check that can actually fail, for code, hooks, skill text and work that is not code, adapted from four MIT skills found in a sweep of 20 GitHub repos (credited in `skills/tester/references/attribution.md`). The tickets, build and check stages load it before they write a check. Typed only.
- New no-model checks in t10 (the straight-on rule, the tester step) and 41 Stop cases for the hook. t10 counts fifteen skills.
- Not proven: whether a live model follows the new lines (no paid run).

## 0.5.1 (2026-12-01)

- **`jack:domain`, the sixteenth skill.** Finds the best domain names, then shows each across every ending (.com and .co by default, then .net, .io, .ai, .app and any that fits the business) with first-year and renewal prices, aftermarket links, a USPTO and handle screen, and a ranked pick. Adapted through `skilly` from coreyhaines31/makerskills `domain` (MIT, commit 402942c); its Domainr, Namecheap and `npx unclaimed` steps were dropped. New script `skills/domain/scripts/tld_grid.py` (three states, RDAP fallback, Vercel prices) with `--self-test`.
- t10 counts sixteen skills.

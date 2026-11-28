# Glossary

## Language

**Next stage**:
The rule in `skills/jack/references/run-folder.md` that a finished stage reads the first stage whose output the run folder lacks and goes on in the same turn.
_Avoid_: handoff rule, chaining

**Driver**:
The jack skill's path or the auto skill when it is running the stages; its steps say how each stage is done.
_Avoid_: orchestrator

**Hold the bar**:
The interview rule that a vague answer gets two pushes with sharper candidates before it is recorded verbatim as `(unanswered)`.
_Avoid_: pushback rule

**Worth building**:
The first question of an interview's round 1, asked only when the request and research do not settle whether to build the work now.
_Avoid_: go/no-go check

**Given up**:
The line in `intent.md` naming the best alternative not chosen and the downside accepted.
_Avoid_: trade-off line, rejected alternative

**Research skill**:
`jack:research`, the plugin's tenth skill, made from agent-reach. It routes any lookup or reading job to one recipe; the research step loads it on every run. Not a stage.
_Avoid_: agent-reach skill (that name now means only the `agent-reach` command)

**Standing question**:
The one question every run's research step asks outside the project: what is the best current way to do this work, and has someone done it already.
_Avoid_: default search, prior-art check

**Approval card**:
The one short message that ends the interview and asks the owner for the run's only approval: 12 lines at most, with what he gets, how it is proven, any decision still his, what was chosen for him, what will wait on him and what is left out.
_Avoid_: intent approval, plan approval, ticket list approval

**Skill inventory**:
Every skill this machine holds, wherever it lives: the session's skill list, the skills behind routers and plugins, and whatever a skill search can reach. `jack:scout` searches and judges it: step 4 of the research step, each ticket, and every Jack skill used alone.
_Avoid_: skill list, installed skills, skill catalog

**S line**:
One chosen skill in a run's `research.md`, written `S<n>` with its name, the path of its SKILL.md, when it is read (research, build or check) and what it is for. Tickets cite S lines on their `**Skills:**` line.
_Avoid_: skill pick, skill entry

**Bystander session**:
A session in a project with an open run that is not the one working it. For the stage hook that means any session other than the one that last wrote the run's `state.md`; it gets no per-prompt line for that run.
_Avoid_: other session, foreign session

**Plan mode**:
The Scout engine's `plan` command (`scripts/scout/scout.py plan`): it takes a list of needs and the context and returns up to three skills per need, each with its path and fit. `jack:scout` runs it; nothing else in Jack does.
_Avoid_: skill search, inventory search, top-up search

**Spec card**:
A hook written as one block before any code: its event, matcher, scope and kind, with the cases it must fire on, must pass and must not be fooled by. Step 3 of `hooker`.
_Avoid_: hook spec, hook brief

**Base rate**:
For a hook: how often the harm really happened in past sessions, and how often the hook would fire where nothing was wrong. Counted before the hook is written and again a day after it is wired (the recount).
_Avoid_: incident count, frequency check

**Rung**:
One of the cheaper fixes below a hook, tried in order: remove the cause, a rule line, a permission rule, a test. A hook is the last rung.
_Avoid_: alternative, fallback

**Advisory hook**:
A hook that only adds context or records something. It fails open: on any error it says nothing.
_Avoid_: soft hook, reminder hook

**Gate**:
A hook that denies, blocks or asks. It denies input it cannot read, and never waves a call through unread.
_Avoid_: guard hook, hard gate, blocking hook

**Cases file**:
A JSON list of payloads with the outcome each must produce, run by `scripts/jack_hook_test.py`. The test of a hook.
_Avoid_: fixtures file, test cases

**Last writer**:
The session whose transcript holds a tool call naming a run's folder, stamped when that run's `state.md` was last modified. The stage hook treats it as the session working the run and sends it the per-prompt line.
_Avoid_: owner session, run owner

**Proof file**:
`evals/proof.md` inside a skill's folder: the need answers, the baseline, the same tasks passing with the skill, and the REFUTE review. `scripts/skilly_check.py gate` checks its shape.
_Avoid_: eval report, test log

**Baseline (skilly)**:
What a fresh helper did on a real task without the skill, quoted word for word and taken before any of the skill's text is written. No failure in the baseline means the skill is not needed.
_Avoid_: RED run, control run, before test

**Typed skill**:
A skill with `disable-model-invocation: true`: it never loads by itself and costs no context; the owner types it or a router points at its file.
_Avoid_: slash-only skill, manual skill

**Vet (skilly)**:
Reading an outside skill folder before anything is copied: three greps, ten red flags and the licence class. `scripts/skilly_check.py vet` lists the hits; the reading is the agent's.
_Avoid_: scan, audit (that is doctor mode, across installed skills)

**jack:scout**:
Jack's skill picker and the only one: the skill (`skills/scout`), its engine (`scripts/scout/scout.py`) and its per-prompt hook. It replaced the separate Skill Scout project on 2026-11-28.
_Avoid_: Skill Scout, the router, skill search

**Judge**:
The paid Claude API call that ranks the top candidates for one need when a key is in the environment. Without it the session reads the candidates and the result says `judged: false`.
_Avoid_: Jev, reranker

- **Stop guard**: the part of the stage hook that runs when a turn ends and refuses the stop once while the session's own run has work left. Not "blocker" or "watchdog".
- **Straight-on rule**: the interview rule that a yes to the last question round starts ground in the same turn when nothing is left for the owner. Not "auto-approve".
- **Twin**: a copy of the thing under test with one rule removed, which a good check must fail. Not "mutant" or "negative fixture".

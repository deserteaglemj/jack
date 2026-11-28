# When present

Jack runs correctly with none of these tools. Each line says how to tell the tool is present, what to do with it, and what to do without it. Check presence once per session and note it in `state.md` under Handoff when the run pauses.

## Plan page

- **Present when** `~/.claude/skills/plan-ui/SKILL.md` exists.
- **With it:** read that file and keep the project's plan page current: one step per ticket, each marked as it finishes, and the run marked finished at the end.
- **Without it:** the ticket table in `state.md` is the plan page.

## Run page

- **Present when** the session has a shell tool (see Shell below).
- **With it:** redraw the run page after every ticket or decision ticket status change and at the end of each stage: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/jack_page.py" <run folder>`. It writes `<run folder>/page.html` (one self-contained page: run status, the map with settled and open decisions, a card per ticket) and prints its path; write that path on the `Page:` line of `state.md`. A failing redraw is noted under Handoff and never stops the run. The plan page above is kept current as well when present.
- **Without it:** write `Page: none: no shell` in `state.md`; the ticket table is the page.

## Failure board

- **Present when** `~/.jack-local/kaizen-ai/tools/failure_log.py` exists.
- **With it:** look-back first lists the board's existing lessons (`python3 -I <path> --help` shows the commands), then records each new lesson with its `lesson` command from `~/.jack-local`. A mistake that matches a delivered lesson is a repeat: say so, and propose a stronger fix than the lesson gave.
- **Without it:** `.jack/pitfalls.md` is the only lesson store.

## claude-mem

- **Present when** the session lists a `save_memory` tool and a memory search tool (`search`, `memory_search` or `smart_search` from claude-mem).
- **With it:** ground searches memory for this project's past decisions and pitfalls and lists what it finds under Past decisions in `facts.md`. Look-back saves the run's locked decisions, rulings worth keeping, and new pitfalls with `save_memory`. A failed save is reported, not retried in a loop.
- **Without it:** memory is the run folders and `.jack/pitfalls.md`. The summary says "claude-mem not present".

## ponytail-review

- **Present when** the session's skill list includes `ponytail:ponytail-review`.
- **With it:** run it on the uncommitted diff before each code commit and fix its Must fix items.
- **Without it:** the per-ticket review in the check skill covers the change.

## Subagents

- **Present when** the session has an Agent (subagent) tool.
- **With it:** builder checks, fact gathering, implementers and reviewers run as fresh subagents with no forked history. Model and effort follow the project's or the owner's model rules; with none, the session's own model. Use isolated git worktrees (`isolation: "worktree"`, or `git worktree add`) for implementers.
- **Without it:** do the subagent's job yourself in a separate pass that starts from only the files its brief names, build tickets one at a time, and record the substitution as a ruling.
- **A failed helper.** A helper has failed when it errors, times out, returns nothing, or returns a report without a part its brief required (a `Proof:` line, a Declined to judge list, sources, a verdict per pick). Then:
  1. Retry it once, as a fresh helper with the same brief plus one line naming what was missing or what failed.
  2. If the retry fails too, do that job yourself from the same brief, in a separate pass, and record a ruling: `R<n>: <helper's job> done in the main session after <the failure, quoted>`.
  Never wait on a helper that has failed, and never mark its ticket `done` on a missing or partial report.
  Done when the job's required parts exist, from the retry or from your own pass, and any own pass has its ruling.

## Calendar

- **Present when** the session lists a tool that creates calendar events (a `create_event` tool, for example).
- **With it:** a dated follow-up becomes an event on the owner's own calendar, with no invitees, no attendees and no notice to anyone. First run the overlap check the principles ask for (in which calendars, what may not overlap). If that check finds a clash the principles do not allow, the item goes to the backlog with its date instead. Each event or dated backlog line is listed under **Dates:** in the Final report.
- **Without it:** the dated follow-up goes to the backlog home in `.jack/homes.md` as a dated line (`templates-project.md`), listed under **Dates:**.

## Pages

- A report page for a person (anything made to be read, not a run file) goes in the Pages home in `.jack/homes.md`. When its Pages rule names a look, a format or an index command, follow it and run the command; with none, write one self-contained HTML page. The run page (`page.html`) is a run file and stays in the run folder.

## Security review

- **Present when** the session's skill or command list includes a security review (`security-review`, for example).
- **With it:** before a ticket whose change touches logins, secrets, permissions or access is `done`, run it on that ticket's change and route every finding (check skill).
- **Without it:** the per-ticket review brief adds: "Review every line that touches logins, secrets, permissions or access, and say for each that you did." The ticket's `Proof:` says "security review not present; ticket review covered those lines".

## Context Mode

- **Present when** the session lists Context Mode tools (`ctx_execute`, `ctx_batch`).
- **With it:** large outputs (test runs, logs, wide searches, long files) go through them, printing only the answer the step needs.
- A schema or version error from them is not a blocker: fall back to plain reads (in parts for long files) and short shell output, and note the fallback in `summary.md`.

## Shell

- **Present when** the session's tool list includes a shell tool (Bash) that is not denied. Read the tool list; never run a command to find out, and after one denied shell call never try another in that run.
- **With it:** git, tests and commits run as the build and check skills say.
- **Without it:** `<project>` is the current working folder (do not guess a git root above it, and write nothing outside it). Do the work with file tools and write `base.txt` as "none: no shell". A ticket whose pass criteria can be shown by reading files back is `done` with that read-back as its `Proof:`. A ticket with a pass criterion that needs a command cannot be proven, so it is never `done`: once its files are written, set it `blocked` with the literal line `Waiting on: a shell to run <the command>` (a missing shell is not a wait on the owner, so never write `Waiting on: the owner` for it), and list it under Blocked and Unproven in the Final report. Nothing is committed; say so under Where.

## Web sources

- **Present when** the session's skill list includes `jack:research` (this plugin's own research skill) and the `agent-reach` command is on the PATH (the first of that skill's Prerequisites).
- **With it:** load `jack:research` before any web search or fetch, in every stage that reads the web, and name it in the brief of every helper that will. When the Skill tool refuses, read `${CLAUDE_PLUGIN_ROOT}/skills/research/SKILL.md` by path. Inside a run it works as its "Inside a Jack run" section says: free tools only, the research step capped at 4 calls (2 more for each later unknown), a later stage's lookup capped by its own recipe, findings written as tagged lines in that stage's file.
- **Without it** (the command is missing): use the session's own web tools, and tag anything read from the web `[cited]` with its link and its "as of" date.
- **No web tool at all** (no working research skill and no web search or fetch tool in the session): write `web not available: local sources only` in `research.md` and tag every outside claim `[assumed]` (`research-step.md`, step 3). The run goes on.

## Skill inventory

The inventory is every skill this machine holds, wherever it lives. A session's own skill list shows only part of it: routers and plugins keep more behind them.

Picking from it is the job of one skill, `jack:scout` (this plugin's `skills/scout/SKILL.md`), and no Jack text judges raw search results anywhere else.

- **In a run:** load `jack:scout` and follow its "Inside a Jack run" section. It runs the plugin's own engine, `python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/scout/scout.py" plan --project <project folder path>`, with `{"needs": [...], "context": "..."}` on stdin, and gives back up to 3 skills per need, each with `skill`, `path`, `description` and `fit`. With a Claude API key in the environment a paid judge has ranked them (`judged: true`, fit 0.4 to 1); without one the entries are the closest by search (`judged: false`, `fit: null`) and scout reads them before choosing. An empty list means no skill fits that need.
- **A Jack skill used alone** (debug, check, look-back, hooker, skilly, or a stage typed by itself) loads `jack:scout` once at its start, with the request as the one need, and loads what it picks before step 1.
- **When the engine fails** (no Python, a non-zero exit, no `needs` list): the inventory is the session's skill list plus the project's router skills (`.claude/skills/ask-*`) and the skills each router names. Read every description once and match the needs against them. Write `no scout engine: session list and routers only` under Searches run, with the error.
- **Loading a chosen skill:** use the Skill tool with the skill's name; when it refuses or the skill is not in the session list, read its SKILL.md by path, in full, with the references it names for the job. A helper gets its skills from its ticket's `**Skills:**` line; a helper with no ticket (a reviewer) gets each skill's name and path in its brief.

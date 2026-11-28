---
name: ground
description: "Jack stage 2: reads the real sources before anything is planned and writes facts.md, every claim tagged verified, cited or assumed, with a code map of paths that exist and a Do not list of things that look right and do not exist. Type /jack:ground <topic>, or reach it through jack."
disable-model-invocation: true
---

# Ground

Goal: the plan rests on what is real, not on what should exist.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md` and the `facts.md` part of `templates.md` before step 1, and `when-present.md` before step 3.

**Used alone** (no run): run "First run in a project" (`run-folder.md`) if `.jack/homes.md` is missing, make the run folder by "New run" with `state.md` showing `Stage: ground` and `Mode: interview`, write its `facts.md` for the request, then go on by "Next stage" in `run-folder.md`. Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

## Tags

Every claim in `facts.md` carries exactly one tag:

- `[verified]`: you ran it or read it in the source during this stage. Give the file and line, or the command.
- `[cited]`: a document says so. Give the link or path. Nothing ran it.
- `[assumed]`: nothing has checked it yet.

An `[assumed]` claim that a ticket depends on becomes that ticket's first pass criterion: it is checked before anything is built on it.

## Steps

1. **List what the work touches.** From `intent.md` (or the request, when used alone): code, docs, APIs, accounts, data, people. Read the principles and `.jack/pitfalls.md`.
   Done when each item has at least one source you will read.

2. **Read the sources, docs first.** For code and APIs, gather facts before you plan anything. With several sources, give each to a fact-gathering subagent with no forked history. Every subagent report must give:
   1. the sources it read (files, URLs) and what it read in each;
   2. exact names, signatures and paths, as they appear in the source;
   3. where to copy from: the file and lines of a working example to follow;
   4. its confidence, and its gaps (what it could not find).
   A report that gives conclusions without sources, or lacks any of the four parts, is a failed helper: follow "A failed helper" in `when-present.md` (one retry with the missing parts named, then gather that item yourself, with its ruling). You write `facts.md`; subagents only gather. For a web source, follow "Web sources" in `when-present.md`.
   Done when every item from step 1 has a report or a read of your own that names its sources.

3. **Past decisions.** Read earlier runs' `intent.md` Locked lines and `rulings.md` under `.jack/` that bear on this work. With claude-mem present, search memory for this project's decisions and pitfalls. List each under Past decisions with its source.
   Done when Past decisions lists what you found, or says none and where you looked.

4. **Write the claims.** Fill Sources read and Claims. Prefer copying a working pattern from the source over describing one from memory.
   Done when every claim has one tag and every `[verified]` claim names a line or a command.

5. **Code map** (code work). The files, symbols and lines the work will touch, each path checked to exist with a command run now (`ls`, `git ls-files`, a search). For work that is not code, map the files, pages or records the work will produce or change.
   Done when every path in the map has been checked to exist, or is marked as a file the work will create.

6. **Do not.** List the methods, parameters, paths and patterns that look right and do not exist, or that the project forbids, each with what to use instead. Anything a README, doc or comment names that the code does not contain belongs here by its exact name. Later stages never call a Do not item as if it exists; if the work truly needs it, building it is its own ticket, recorded as a ruling. Add every pitfall from `.jack/pitfalls.md` that applies to this work.
   Done when the list has every trap you met in step 2 and every applicable pitfall, or says none.

Then follow "Next stage" in `run-folder.md` in the same turn: in a run with an approved intent that means setting `Stage: tickets` in `state.md`, reading `${CLAUDE_PLUGIN_ROOT}/skills/tickets/SKILL.md` in full and going on. Grounding is not a place to stop or report.

Done when `facts.md` exists, every claim carries a tag, and every path in the code map exists or is marked new.

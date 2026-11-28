# Limits

- Claude Code only. No MCP servers, commands or agents. Five scripts (Python standard library only): `scripts/skilly_check.py` checks a skill, a folder to adopt, a set of skills and a proof file for `skilly`; `scripts/jack_page.py` draws a run's status and map as an HTML page; `scripts/jack_stage_hook.py`, the stage hook, reminds the session working an open run on each prompt, and lists open runs at session start (it blocks nothing; `JACK_STAGE_HOOK=off` in the environment switches it off); `scripts/jack_hook_test.py` tests any hook command against sample payloads for the `hooker` skill. `scripts/scout/scout.py` is the skill picker and the second hook: on each prompt it names the three closest skills from the skill folders on your machine, keeps a cache in `~/.cache/jack-scout`, never calls the API from the hook, and is switched off with `JACK_SCOUT=off`. Everything else is rules the agent follows, not code that enforces them.
- Mostly rules the agent follows, not code that enforces them. The two hooks only add a reminder line and block nothing (`JACK_STAGE_HOOK=off` and `JACK_SCOUT=off` switch them off).
- Version 0.4.2. It is young, and the two below-target measures above are real.
- Tested with Sonnet on small fixtures, not on a large real codebase (`tests/README.md`).
- Memory across sessions is only as good as claude-mem's saving. Without it, memory is the run folders and `.jack/pitfalls.md`.
- Optional tools (plan page, failure board, claude-mem, ponytail-review, subagents) are used when present. `skills/jack/references/when-present.md` says what changes without each.
- `research` expects command-line tools listed in its Prerequisites (`skills/research/SKILL.md`).
- `offer` and `scout` have no scored model runs yet (`CHANGELOG.md`, 0.4.1 and 0.4.2).
- Jack never pushes, never merges the integration branch into another branch unless the request covers it, and never does a real stop (money, messages, publishing, permanent deletes, account or permission changes, secrets).
- Tests: `evals/` (cases for `claude plugin eval`) and `tests/` (shell trials and the scorer). See `tests/README.md` for what they prove and what they do not.

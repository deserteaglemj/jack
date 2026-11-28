# Doctor

A checkup across many skills. Doctor reads and reports; it changes nothing. Each fix it suggests is an update, done by `update.md`, and each removal is the owner's decision.

"check" is the command named at the top of SKILL.md.

## Steps

1. **Pick the roots.** Every folder that holds skills for the sessions in question, each that exists: the user's skills folder, the project's `.claude/skills`, a plugin's `skills`, the plugin cache when installed plugins are in scope. Say which roots you took and which you left out.
   Done when the roots are listed.

2. **Run the checker.** `check doctor <root> <root> ...` (add `--strict` to make any finding a failing exit, `--threshold` to move the collision line from 0.5). It prints:
   - **stale path:** a `references/`, `scripts/`, `assets/` or `evals/` file a SKILL.md names that is not there. The skill will send an agent to a missing file.
   - **duplicate name:** the same name in two places. Only one loads; which one depends on the host. Often a plugin copy beside a local copy.
   - **descriptions collide:** two skills that load by themselves and share more than half of the shorter description's words. Typed skills are left out: they do not compete to load.
   Then run `check lint <skill folder>` on any skill you will report on in detail.
   Done when the output is saved or quoted in the report.

3. **Read before you judge.** The checker compares words, not meaning. For each collision, read both skills: two skills on one subject with different jobs (a builder and a reviewer) are fine when each description says when to use it and not the other. Two skills with different words and the same job will not be listed at all: for those, use the meaning search when present, and the owner's own complaints ("the wrong skill keeps loading").
   Done when each listed pair is marked real or fine, with one line of why.

4. **Report, by finding.**
   | Finding | Usual fix | Who decides |
   |---|---|---|
   | Stale path | Restore the file or fix the line | You, by update |
   | Duplicate name | Keep one; the other is removed or renamed | The owner (a removal) |
   | Real collision | Narrow one description, or merge the two skills | You for a description; the owner for a merge |
   | A skill that fails lint | Fix it by update | You |
   | A skill with no proof file | Not a defect in an old skill; note it. Prove it when it is next changed | No one yet |
   Low use alone never justifies removal. Nothing is deleted in doctor mode.
   Done when every finding has a fix, an owner, and the command that showed it.

## Outside tools, when present

- **Router check.** Present when `~/.jack-local/scripts/ask_router.py` exists: `python3 -I <that path> check` lists projects with no router, router rows that point nowhere, and skills no router names.
- **Review ledger.** Present when `~/.jack-local/scripts/skill_audit.py` exists: its `due` command lists skills whose review date passed, that changed since their last decision, or that went unused for 90 days. A skill younger than 30 days has no use record yet and is judged by reading it.
- **Meaning search.** As in `create.md`.
- Without them, the checker's output and your reads are the checkup; the report says which tools were absent.

Done when the report is sent and no skill file has changed.

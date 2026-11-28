# Skill and instruction text

Jack proves a rule in a skill file with a free text check: a function in `tests/trials/run.py` (or beside it) that reads the real file and returns pass or fail with a reason, like the `t10` checks. A live model run would show whether an agent follows the rule, and costs money; the text check shows only that the rule is written where the agent will read it. Say which one you ran.

## What to check

- **Every part of the rule, together.** A rule has parts (the condition, the action, the timing). Check that one passage (a paragraph or a list item) holds all of them. Words scattered over a file pass a loose check and teach nothing. An exception may sit in the next passage; check that it is there and still carries its own condition and action.
- **The words the agent acts on.** Check for the condition and the action in the skill's own terms ("Decide now", "in the same turn", "starts ground"), and that the action is not negated.
- **The pointers that make it reachable.** A rule nobody is sent to is dead: check that every stage that must follow it names it (the `a_stages_point_at_rule` shape).
- **The real file.** The check reads the plugin's own file at its real path. Never write the rule text yourself and then a check that matches your own wording: write the check from the ticket's pass criterion, then run it on the real file after the skill is edited.

## The loophole copies

Copy the real skills folder to a temp folder (the trials' `self_test` does `shutil.copytree`), break the copy, and assert the check fails on it. One copy per way the rule can be lost:

- the rule removed;
- one part dropped ("in the same turn" gone, the exception gone);
- the rule turned into its opposite, with every word the check looks for still present ("does not start ground in the same turn");
- the condition and the action split over two passages;
- the pointer removed from one stage.

The real plugin must pass and every copy must fail; each pair goes in `self_test` as two `expect(...)` lines, as t08 and t10 do. A loophole you named and did not build is the first thing a reviewer will build.

## Read the whole checker

Before you rely on a check that already exists, read its function to its `return` and list every assertion it makes (a list made from half the function misses what the other half asserts). Run it once on a rough copy of the change to see what it really trips on.

## Run it where it lives

Run the check through the runner that will run it (`python3 tests/trials/run.py --self-test`, then `--trial <name>`), not only as a loose script. `--trial` takes only names in the runner's `TRIALS` table, so a new trial gets its entry there, or the check joins an existing trial's checks function. The runner writes its results under `tests/results/raw/`, which git ignores.

## What it proves

Write the sentence: "This check proves `<file>` holds `<the parts>` in one passage and that `<stages>` point to it. It does not prove an agent follows the rule; that needs a live run (unproven)." A pattern check reads its patterns and nothing else: say which wordings it would miss.

Done when the check reads the real file, the real plugin passes, every loophole copy above fails inside `self_test`, the check ran through its runner, and the what-it-proves sentence is in the ticket.

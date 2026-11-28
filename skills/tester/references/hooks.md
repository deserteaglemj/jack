# Hooks

A hook's check is a cases file run by `scripts/jack_hook_test.py`. jack:hooker owns the whole job of making a hook (base rate, spec, wiring, live proof); this file is how its cases are built so they can fail. Follow hooker's step 3 (the spec card) and step 5 (test first) with these rules.

## Where each case comes from

- **The payload shape from the spec, read today.** Save the hooks page (hooker step 2 names it) and print the event's input section with `python3 scripts/jack_hook_test.py section <saved file> "<Event> input"`. No saved copy in the repo is not a reason to skip this: fetch it now, and with no way to fetch it, mark every case that uses a field outside the sample payloads "made by hand: spec not read". Every field a case uses is a field that section names. A field it does not name, or names without a shape, is an assumption: find one real payload (a sample in `skills/hooker/payloads/`, or a debug log of a real call) before a case depends on its shape, and until then write "made by hand" in the case name.
- **Repo state from real files.** A state.md, a transcript line or a run folder is copied from a real run (the run folders under `.jack/`, the session files under the Claude projects folder, when present), never typed from memory. A transcript line keeps its real shape: a tool call is a `tool_use` line, a result is a `tool_result` line, and a case that stands for "the session read the file" uses the read's tool call, not its result: a result line would pass the case for the wrong reason.
- **Message text from the skill that writes it.** When a hook keys on a message (a question round, an approval card), copy the marks from the skill file that defines that message, and add a case that ties the two: if the skill's wording changes, a case fails.
- **Outcomes from the runner's table.** Use the runner's words (`silent`, `context`, `deny`, `allow`, `ask`, `block`), and check what counts as each in the runner's header and the spec's exit code table, not from memory: a rule restated from prose drifts from the source's own table.

## The set of cases

- **Must fire, must pass, near miss,** at least one each, from the spec card.
- **One control per allow rule.** For each reason the hook lets an action through (a flag set, a list non-empty, a run paused), a pair of cases on the same input with only that field flipped: one must block, one must pass. A hook that ignores the rule fails exactly one case.
- **The edges hooker's step 4 asks for:** the off switch, unreadable input, a missing field. The runner adds an empty and a broken payload by itself.
- **The budget the hook states,** passed as `--budget-ms`, not the runner's default.
- **The loop guard,** for a hook that can block a stop: a case with `stop_hook_active` true must pass.

## Red, twin, green

- Red: run the cases against the command `true` and keep the summary line. Every must-fire case fails. A command whose script is missing errors instead of failing and proves nothing (hooker's failure policy).
- Twin: run them against a hook that does the near-miss wrong (a copy of the real hook with one rule removed, in a scratch folder). It must fail the case for that rule.
- Green: the real hook, with the exact command string and interpreter the config will hold, prints `0 failed` with the median inside the budget.

## What it proves

A green cases file proves the script answers these payloads this way. It does not prove Claude Code sends that payload, wires the hook, or acts on the answer: that is hooker's step 7, a live session.

Done when every case names where its payload and repo state came from, every allow rule has its control pair, the red line against `true` and a failing twin are on file, and the green line uses the stated budget.

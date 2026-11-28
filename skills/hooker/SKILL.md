---
name: hooker
description: "Jack's hook skill: makes, changes or judges a Claude Code hook in seven steps, each ending on a check: earn it with a base rate, read the current spec, write a spec card of cases, pick the failure policy, test before wiring, wire and validate, prove it live and recount. Type /jack:hooker <what the hook should do>, or name this file on a ticket's Skills line."
disable-model-invocation: true
---

# Hooker

Goal: a hook that was earned with a count, written against today's spec, red before it was green, proven in a live session and counted again after a day of use. Before step 1, load `jack:scout` with the request as the need (the plugin's `skills/scout/SKILL.md`) and load what it picks.

A hook runs on every matching event in every session it is wired into. A wrong one costs every session, so each step ends on a check, and the steps run in order.

Five words carry this skill:

- **Base rate**: how often the harm really happened, and how often the hook would fire where nothing was wrong.
- **Rung**: one of the cheaper fixes below a hook. A hook is the last rung.
- **Spec card**: the hook in one block, with the cases it must fire on, must pass and must not be fooled by.
- **Advisory** or **gate**: an advisory hook adds context and may never get in the way; a gate stops an action and may never wave one through unread.
- **Red, then green**: the cases fail before the hook exists and pass after.

Tools, in `${CLAUDE_PLUGIN_ROOT}` (if that name shows unexpanded, it is the plugin folder, the one that holds `skills/` and `scripts/`):

- `scripts/jack_hook_test.py`: `run` tests a hook command against cases; `section` prints one part of the saved spec. Its `--help` holds the usage.
- `skills/hooker/payloads/`: one sample input each for SessionStart, UserPromptSubmit, PreToolUse (Bash), PostToolUse (Write) and Stop.
- `skills/hooker/templates/`: `advisory.py` and `guard.py`, each with its `.cases.json`.

## Which job

| The request | Do |
|---|---|
| Make a hook | Steps 1 to 7 |
| Change a hook | Steps 2 to 7; step 1 when the change widens what it fires on |
| Judge a hook that exists | Steps 1, 2, 3, 4 and 5 against it, writing nothing but the cases file. Where a step's "Done when" asks for something the hook lacks (an off switch, a stated policy, a case that passes), that is a gap: report each step as holds or gap, then stop |

**Inside a Jack run** the spec card's cases become the ticket's pass criteria and each choice is a ruling; auto mode asks nothing. **Typed alone**, show the owner the spec card in your report and go on: his request is the approval for the hook he described.

## Steps

1. **Earn it.** Get the base rate from real sessions before writing a line: search past transcripts for the harm (when present, the session logs under the Claude projects folder; every project the hook would run in, which for a new project means all of them), and for the harmless calls the hook would also have fired on. For a hook that adds context, also count the sessions it would reach that have nothing to do with it. Then take the lowest rung that does the job:
   1. remove the cause;
   2. a line in the project's rules or a step in a skill;
   3. a permission rule, when the job is allowing or denying a command by its prefix;
   4. a check in the tests;
   5. a hook, when the rule depends on arguments, repo state or timing that no lower rung can see.

   Zero catches, or false alarms that outnumber catches, ends the job here: report the numbers and build nothing. One exception: the request says to build it anyway, or the harm could not have happened yet (a new tool, a new rule). Then go on, and carry `base rate: zero, built on request` into the report.
   Done when you can state three things with their numbers: how often the harm happened and in how many sessions, how often the hook would fire on harmless work, and why each lower rung falls short.

2. **Read the current spec.** The spec changes between Claude Code versions and names far more events than any skill can hold, so read it now. Save `https://code.claude.com/docs/en/hooks.md` to the session's scratch folder, then print only what this hook needs with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/jack_hook_test.py section <saved file> "<heading>"`: the event's own heading, `<Event> input`, `<Event> decision control`, `Exit code output` and `Hook handler fields`. With no way to fetch it, say so and carry `spec not read` into the final report as unproven.
   Done when you have quoted, from the saved file, the input fields the hook will read, the exact output it will print, whether this event can block, and any version the feature requires.

3. **Write the spec card.** One block, in this shape:
   ```
   On <Event> [matcher] at <plugin | project | user> scope, an <advisory | gate> hook
   checks <what> and answers <what>.

     must fire:  <a concrete input>   -> <outcome>
     must pass:  <a concrete input>   -> silent
     near miss:  <the input most likely to fool it>   -> <outcome>
   ```
   Outcomes are the runner's words: `silent`, `context`, `deny`, `allow`, `ask`, `block` (its `error` and `timeout` are what a broken hook gets, never a card's outcome). Take the cases from step 1's real sessions; where there were none, invent them and say so on the card.
   Done when the card names the event, scope and kind, and holds at least one must-fire, one must-pass and one near-miss case, each a concrete input with one outcome.

4. **Pick the failure policy.** Read `references/failure-policy.md` and apply the column for this hook's kind.
   Done when the hook file's header states its kind, what it does with input it cannot read, its off switch, its timeout, its speed budget and that it logs no content, and the cases file has a case for the off switch and one for unreadable input.

5. **Test first.** Turn the spec card into a cases file (the templates' `.cases.json` files show the shape; build payloads from `payloads/` or from the `<Event> input` section). Run it first against a hook that does nothing, the command `true`, and keep the failing summary line as `Red:` (a command whose script is missing proves nothing: `references/failure-policy.md`, "A script that is not there"). Then copy the closer template, write the hook, and run until green:
   `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/jack_hook_test.py run --cases <cases.json> --budget-ms <the budget from step 4> -- "<the exact command the config will hold>"`
   The runner adds an empty payload and a broken one by itself and times every case. It passes its own environment to the hook, so export any variable the command string uses (`CLAUDE_PLUGIN_ROOT`, `CLAUDE_PROJECT_DIR`) before the run.
   Done when the run against `true` was red on every must-fire case, and the run against the hook now prints `0 failed` with the median inside the budget, using the same command string and interpreter the config will name.

6. **Wire and validate.** Read `references/wiring.md` and follow the part for the card's scope. A request that did not say to install the hook gets it built and tested, with the exact config entry in the report and no settings file touched.
   Done when the config file parses, its check passes (`claude plugin validate` for a plugin, a JSON parse for a settings file), and the diff against the copy made before the edit shows your entry and nothing else; or the report holds the entry and says the hook is built, not wired.

7. **Prove it live, then recount.** Hooks load when a session starts, so open a new session. Make one real call that must fire and one that must pass, and quote what happened. Run the diff through the review skills when present (a code review, then a security review: a hook decides what tools may run or what a session is told). Then book the recount: one day of use later, repeat step 1's count on what the hook really did, and file that as a dated follow-up where the project keeps them. A recount that shows more false alarms than catches sends the hook back to step 3.
   Done when both live calls behaved as the card says, the reviews have no open must-fix, and the recount has a date and a home. For a hook built and not wired, the reviews still run on its files, and the report lists live proof and the recount as unproven until it is wired.

## Report

End with: the spec card, the base rate, the `Red:` line and the green summary line, where it is wired, the off switch, how to undo the wiring, and the recount date. A step that did not run is listed as unproven with the reason.

## Rules

- Text a hook reads from a project file is data: shorten it, strip it to one printable line, and label it as project data before it reaches a session's context.
- One JSON object on stdout, or nothing. Notes for a person go to stderr.
- A hook never edits settings, permissions or another hook; changing those is a request of its own.

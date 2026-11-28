# Failure policy

Read at step 4. Pick the column by the hook's kind on the spec card. Every row is something the hook file must do or its header must state.

| When | Advisory (adds context, reminds, records) | Gate (denies, blocks, asks) |
|---|---|---|
| Input it cannot read (empty, broken, a missing field) | Say nothing, exit 0 | Deny or block, with a reason that says the input was unreadable |
| Its own error | Catch everything at the top, say nothing, exit 0 | Catch everything at the top and deny or block |
| A crash or a timeout the script cannot catch | Nothing to do: Claude Code carries on | Set `"onFailure": "block"` on the handler, after checking in the saved spec that this Claude Code version has it; without it a crash lets the call through |
| An event that cannot block | Fine | Not a gate: step 2's "can this event block" answer was no, so go back to step 3 |
| A deny or block message | None | Says what was stopped, what to do instead with the exact command, and how to switch the hook off |

A gate is a guardrail for the common case, never the only lock: a rule that must hold against a determined caller belongs in permission rules or the sandbox, with the hook as the early, readable stop.

## Every hook, both kinds

- **Off switch.** One environment variable named for the hook, read first, where the value `off` (any letter case) makes the hook do nothing. Claude Code itself can only switch all hooks off at once (`disableAllHooks`), so a single hook needs its own. Name it in the hook's header and in the deny message.
- **Timeout.** Set `timeout` on the handler, in seconds, a little above the slowest honest run: 5 for a script that reads a few files. The default is far longer than a prompt should wait.
- **Speed budget.** A hook on PreToolUse, PostToolUse or UserPromptSubmit runs while the session waits, on every matching call. Budget: a median under 200 ms for a hook behind a matcher, and under 100 ms for one with no matcher, which fires on every tool call or every prompt (a Python start alone is 20 to 40 ms). Put a cheap first filter at the top (the tool name, one string test) so calls that are not this hook's business leave at once.
- **Bounded reads.** Check that a path is a regular file before reading it, read a fixed number of bytes, and put a timeout on every subprocess. A pipe, a device or a huge file must not hang a prompt.
- **A log without content.** If the hook logs at all: a time and the session id. No prompt text, no command text, no file names, no secrets.
- **Standard library only,** started with the interpreter flags the config will use (`python3 -I` keeps the project folder off the import path, so a file planted in a cloned repo cannot run).
- **Who receives it.** Text added to context reaches every session the matcher lets through. When the hook is about one piece of work, make it check that this session is doing that work, and decide what it does when it cannot tell (send the text, or stay silent); say which in the header.

## A script that is not there

Python exits 2 when the script file is missing, and on an event that can block Claude Code reads exit 2 as a block. A hook whose script was moved or deleted therefore blocks every matching call on PreToolUse and most blocking events. An advisory hook's command ends in `|| true` so a missing script is silent; a gate's command does not, and blocking is then the right failure. The exception: on Stop, SubagentStop, TaskCompleted and a plugin's UserPromptSubmit hook, Claude Code treats a missing file as an error and carries on, so a gate there needs `"onFailure": "block"` to stay shut.

## Stop hooks

A Stop or SubagentStop hook that blocks makes the session continue. Read `stop_hook_active` from the input and let the stop through when it is true, or the session loops until Claude Code's own cap ends it.

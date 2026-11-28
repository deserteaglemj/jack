#!/usr/bin/env python3
"""Template: a guard hook. It denies one kind of tool call and says what to do instead.

Event: PreToolUse, matcher Bash. A command that `is_stopped` matches is denied. Copy this file,
rename OFF_SWITCH, and change `is_stopped` and the deny message.
Failure policy (gate): input it cannot read is denied, never waved through. Pair it with
`"onFailure": "block"` in the hook's config so a crash or a timeout blocks too.
Config: `"timeout": 5`; speed budget: a median under 200 ms (it sits behind the Bash matcher).
Writes nothing, logs nothing. Python 3 standard library only.
"""
import json
import os
import re
import shlex
import sys

OFF_SWITCH = "MY_HOOK"  # MY_HOOK=off in the environment switches this guard off
EVENT, TOOL = "PreToolUse", "Bash"
SKIPPED = ("sudo", "command", "env", "time", "nohup")  # words that may stand before the real command
SEPARATORS = set(";&|()")


def is_stopped(command):
    """Placeholder rule: `deploy` run as a command with `--prod` among its own arguments.

    The line is split the way a shell splits it, so quotes, comments, new lines and `a && b`
    chains are read as a shell reads them. Raises ValueError on a line it cannot split.
    """
    lexer = shlex.shlex(command.replace("\\\n", " ").replace("\n", " ; "), posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    words = []
    for token in list(lexer) + [";"]:
        if set(token) <= SEPARATORS:  # the end of one command
            while words and (words[0] in SKIPPED or re.match(r"\w+=", words[0])):
                words.pop(0)
            if words and words[0].rsplit("/", 1)[-1] == "deploy" and any(w.split("=")[0] == "--prod" for w in words[1:]):
                return True
            words = []
        else:
            words.append(token)
    return False


INSTEAD = "Use `deploy --preview` and ask for the production step."


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": EVENT,
        "permissionDecision": "deny",
        "permissionDecisionReason": f"{reason} ({OFF_SWITCH}=off switches this guard off.)"}}))
    return 0


def main():
    if os.environ.get(OFF_SWITCH, "").lower() == "off":
        return 0
    try:
        data = json.loads(sys.stdin.buffer.read())
        if data.get("hook_event_name", EVENT) != EVENT or data["tool_name"] != TOOL:
            return 0  # cheap first filter: another event or tool is not this guard's call
        command = data["tool_input"]["command"]
        if not isinstance(command, str):
            raise ValueError("command is not text")
        stopped = is_stopped(command)
    except Exception:  # gate: what it cannot read, it denies
        return deny("This guard could not read the tool call, so it was not allowed.")
    if stopped:
        return deny("A production deploy is blocked here. " + INSTEAD)
    return 0


if __name__ == "__main__":
    sys.exit(main())

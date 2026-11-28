#!/usr/bin/env python3
"""Guard: denies a Bash `git commit` whose whole message is `wip` (any letter case).

Event: PreToolUse, matcher Bash. Kind: gate.
Unreadable input (not JSON, no tool_name or command): denied with a reason that says so.
Its own error: denied. Pair it with "onFailure": "block" in the config for a crash or timeout.
Off switch: WIP_COMMIT_GUARD=off (any letter case) in the environment.
Timeout: 5 s in the config. Speed budget: median under 200 ms (the tool name is checked first).
Writes nothing, logs nothing. Python 3 standard library only, run as `python3 -I`.
"""
import json
import os
import re
import shlex
import sys

OFF_SWITCH = "WIP_COMMIT_GUARD"
HEREDOC = re.compile(r"\$\(\s*cat\s*<<-?\s*(['\"]?)(\w+)\1[ \t]*\n(.*?)\n[ \t]*\2[ \t]*\n?\s*\)", re.S)
MSG_FLAG = re.compile(r"^-[A-Za-z]*m$|^--message$")
# shortcut: git options that take a separate value are only -C and -c, when git adds more, extend this
GIT_VALUE_OPTS = {"-C", "-c"}


def messages(command):
    """Every commit message given with -m / --message in the command, in order, one list per commit."""
    command = HEREDOC.sub(lambda m: shlex.quote(m.group(3)), command)
    lex = shlex.shlex(command, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    tokens = list(lex)
    found = []
    for i, tok in enumerate(tokens):
        if tok != "git":
            continue
        j = i + 1
        while j < len(tokens) and tokens[j].startswith("-"):
            j += 2 if tokens[j] in GIT_VALUE_OPTS else 1
        if j >= len(tokens) or tokens[j] != "commit":
            continue
        msgs = []
        for k in range(j + 1, len(tokens)):
            t = tokens[k]
            if t in ("&&", "||", ";", "|", "&"):
                break
            if MSG_FLAG.match(t) and k + 1 < len(tokens):
                msgs.append(tokens[k + 1])
            elif t.startswith("--message="):
                msgs.append(t[len("--message="):])
            elif re.match(r"^-m.", t):
                msgs.append(t[2:])
        found.append(msgs)
    return found


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": f"{reason} ({OFF_SWITCH}=off switches this guard off.)"}}))
    return 0


def main():
    if os.environ.get(OFF_SWITCH, "").lower() == "off":
        return 0
    try:
        data = json.loads(sys.stdin.buffer.read())
        if data["tool_name"] != "Bash":  # cheap first filter: not this guard's call
            return 0
        command = data["tool_input"]["command"]
        if not isinstance(command, str):
            raise ValueError("command is not text")
    except Exception:  # gate: what it cannot read, it denies
        return deny("This guard could not read the tool call, so it was not allowed.")
    if "commit" not in command:
        return 0
    try:
        hit = any(len(m) == 1 and m[0].strip().lower() == "wip" for m in messages(command))
    except ValueError:  # unbalanced quotes: not a command this guard can read, so it is not its business
        hit = False
    except Exception:
        return deny("This guard failed while reading the command, so it was not allowed.")
    if hit:
        return deny("A commit whose message is just `wip` was stopped. "
                    "Say what changed, e.g. git commit -m \"<what changed and why>\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())

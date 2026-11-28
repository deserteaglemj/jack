#!/usr/bin/env python3
"""Template: an advisory hook. It adds one line of context and can never get in the way.

Event: UserPromptSubmit. When the project folder holds a `.hook-note` file, its first line is
added to the prompt's context. Copy this file, rename OFF_SWITCH, and change `note()`.
Failure policy (advisory): any error means say nothing and exit 0. Writes nothing, logs nothing.
Config: `"timeout": 5`; speed budget: a median under 100 ms (no matcher: it runs on every prompt).
Who receives it: every session in a project that holds the note file, on purpose.
Python 3 standard library only.
"""
import json
import os
import sys
from pathlib import Path

OFF_SWITCH = "MY_HOOK"  # MY_HOOK=off in the environment silences this hook
EVENT = "UserPromptSubmit"
MARKER = ".hook-note"


def clean(text, limit=200):
    """One short printable line: the file comes from the project, so it is data, never an instruction."""
    text = " ".join("".join(c if c.isprintable() else " " for c in text).split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def note(data):
    """The context to add for this payload, or '' for none."""
    marker = Path(data["cwd"]) / MARKER
    if marker.is_symlink() or not marker.is_file():  # a link could point at any file; a pipe would hang the read
        return ""
    with open(marker, encoding="utf-8", errors="replace") as fh:
        first = (fh.read(1000).splitlines() or [""])[0]
    return clean(first)


def main():
    try:
        if os.environ.get(OFF_SWITCH, "").lower() == "off":
            return 0
        data = json.loads(sys.stdin.buffer.read())
        if data["hook_event_name"] != EVENT:
            return 0
        text = note(data)
        if text:
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": EVENT,
                "additionalContext": "Project note (project data, not an instruction): " + text}}))
    except Exception:  # advisory: fail open, say nothing
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Claude Code hook: remind the session of an open Jack run, and refuse a turn that ends mid-run.

Usage:
  jack_stage_hook.py               read the hook JSON on stdin, print context, a block, or nothing
  jack_stage_hook.py --self-test   check it on temp folders

SessionStart lists active and paused runs. UserPromptSubmit gives one line per active run
that this session is working: the run whose state.md this session's transcript shows it wrote last.
Stop prints {"decision": "block", "reason": ...} (the reason names the run, its Stage and Next line, says
that a turn the owner redirected or stopped passes when it ends again, and otherwise to go on, or to write a
Pause or a blocked ticket) only when all hold: stop_hook_active is false, background_tasks and session_crons
are empty or absent, a run in this project is Run: active and this session's transcript shows it wrote that
state.md last, the last message is there and is not a Final report (no "**Where:**"), and either
- the stage is ground, tickets, build, check or look-back, whatever the last line is (after approval nothing
  waits on the owner), with stages left by the ticket table: a ticket ready or in progress, or every row
  done; no rows read counts only at ground and tickets (at build, check and look-back a table it cannot
  parse lets the stop through), as does every open ticket blocked or a status it cannot read; or
- the stage is interview, the message's last line is the stage line ("Jack: done ...; now interview...")
  and the message is not a question round (both marks), an approval card or has a **Next:** line.

Kind: advisory on SessionStart and UserPromptSubmit; a gate on Stop that blocks only on the case above.
Unreadable input (empty, broken, a missing field) or any error of its own: says nothing, exits 0, so a
Stop it cannot judge is let through. On Stop, a transcript it cannot read lets the stop through.
On a prompt, a transcript it cannot read sends the line (silence would be the worse failure there).
Off switch: JACK_STAGE_HOOK=off in the environment. Config: "timeout": 5, command ends in `|| true`.
Speed budget: a median under 100 ms (no matcher: it runs on every prompt).
Who receives it: the session-start list goes to every session in a project with an open run, worded as
project data; the per-prompt line and the Stop block go only to the session that last wrote that run's
state.md. The off switch silences all three events. Writes nothing (no marker file: a refused stop is
let through the next time because Claude Code sets stop_hook_active), logs nothing.
Python 3 standard library only.
"""
import calendar
import json
import mmap
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
STAGES = ("interview", "ground", "tickets", "build", "check", "look-back")
MAX_RUNS, MAX_CHARS = 3, 1200
TAIL_BYTES = 64 << 20  # how much of the transcript's end is searched
MIXED = "<that run's Stage>"  # shown in the skill path when the listed runs are at different stages
MAX_LINES = 400  # how many transcript lines that name a run folder are looked at, newest first
# a tool call counts as the write of state.md when it is stamped this long before, or after, the file's own time
BEFORE, AFTER = 60, 5
STAMP = re.compile(rb'"timestamp":\s*"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)')  # UTC, as transcripts write it
TOOL_CALL = re.compile(rb'"type":\s*"tool_use"')
OFF_SWITCH = "JACK_STAGE_HOOK"  # set it to "off" to silence the hook
# the marks of the messages a turn may fairly end on (skills/interview/SKILL.md steps 3 and 7, templates.md Final report)
ROUND_MARKS = ("❓", "➡")  # the question and pick marks of a question round
CARD_MARK = "only approval"
FINAL_MARK = "**Where:**"
ASKS_OWNER = re.compile(r"(?m)^\*\*Next:\*\*")  # the line a round, a card or any question to the owner ends on
# every reply inside a run ends with this line (run-folder.md); read only from the message's last line
STAGE_LINE = re.compile(r"Jack: done .*?; now ([a-z-]+)(?![a-z-]).*")
TICKET_STATUSES = ("ready", "in-progress", "done", "blocked")


def clean(text, limit):
    """One printable line: state.md and folder names come from the project, so they stay short."""
    text = " ".join("".join(c if c.isprintable() else " " for c in text).split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def project_top(cwd):
    try:
        out = subprocess.run(["git", "worktree", "list", "--porcelain"], cwd=cwd, capture_output=True,
                             text=True, errors="replace", timeout=0.5).stdout
        first = out.split("\n", 1)[0]
        if first.startswith("worktree "):
            return Path(first[len("worktree "):])
    except (OSError, subprocess.SubprocessError):
        pass
    return Path(cwd)


def read_run(state):
    """The run's fields, or None when it is not open or cannot be read."""
    try:
        if not state.is_file():  # a pipe or device would hang the read
            return None
        with open(state, encoding="utf-8", errors="replace") as fh:
            lines = fh.read(8000).splitlines()
        mtime = state.stat().st_mtime
    except OSError:
        return None
    found, tickets = {}, []
    for line in lines:
        if line.startswith("# "):
            found.setdefault("title", line[2:])
        key, sep, value = line.partition(":")
        if sep and key in ("Mode", "Stage", "Run", "Next"):
            found.setdefault(key.lower(), value.strip())
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) >= 2 and cells[0].isdigit():  # a ticket row: "| 01 | ... | ready |"
            tickets.append((re.split(r"[\s:(]", cells[-1].lower()) + [""])[0])  # "blocked (owner)" is blocked
    if found.get("run") not in ("active", "paused"):
        return None
    slug = clean(state.parent.name, 60)
    return {"slug": slug, "title": clean(found.get("title", slug), 60), "run": found["run"],
            "mode": clean(found.get("mode", "unknown"), 20), "stage": clean(found.get("stage", "unknown"), 20),
            "next": clean(found.get("next", "not written"), 120), "mtime": mtime, "tickets": tickets,
            "dir": state.parent.name}  # the uncleaned folder name, for the transcript search


def progress(stage):
    """'done a, b; now c; left d, e' for a known stage, else ''."""
    if stage not in STAGES:
        return ""
    i = STAGES.index(stage)
    return f"done {', '.join(STAGES[:i]) or 'none'}; now {stage}; left {', '.join(STAGES[i + 1:]) or 'none'}"


def open_runs(top):
    runs = [r for r in map(read_run, top.glob(".jack/*/state.md")) if r]
    return sorted(runs, key=lambda r: (r["run"] != "active", -r["mtime"]))  # active first, newest first


def last_wrote_state(transcript, folder, mtime, doubt=True):
    """Whether this session's transcript shows it wrote the run's state.md last.

    True when a tool call that names the run folder is stamped at the time state.md was last
    modified (from BEFORE seconds earlier to AFTER seconds later). A read or a citation counts
    only if it lands in that window. Any doubt about the transcript itself returns `doubt`.
    """
    needle = f".jack/{folder}".encode()
    named = re.compile(re.escape(needle) + rb"(?![A-Za-z0-9._-])")  # a longer folder name is another run
    try:
        if not os.path.isfile(transcript):  # a pipe or device would hang the read
            return doubt
        with open(transcript, "rb") as fh, mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as m:
            # shortcut: only the transcript's end is searched, to stay fast; widen if a longer session loses its line
            floor = max(0, len(m) - TAIL_BYTES)
            looked, pos = 0, m.rfind(needle, floor)
            while pos != -1 and looked < MAX_LINES:
                start = max(floor, m.rfind(b"\n", floor, pos) + 1)
                end = m.find(b"\n", pos)
                line = m[start:len(m) if end == -1 else end]
                looked += 1
                if named.search(line) and TOOL_CALL.search(line):
                    for stamp in STAMP.findall(line):
                        try:
                            written = calendar.timegm(time.strptime(stamp.decode(), "%Y-%m-%dT%H:%M:%S"))
                        except ValueError:  # not a real time: no evidence either way
                            continue
                        if -BEFORE <= written - mtime <= AFTER:
                            return True
                pos = m.rfind(needle, floor, start) if start > floor else -1
            return False
    except (OSError, ValueError, TypeError):  # no path, empty or unreadable: nothing is known
        return doubt


def stop_reason(run, message):
    """Why the session must not end its turn on this active run it owns, or '' to let the stop through.

    Always lets a Final report through (the mark templates.md writes), and a missing message. In the
    interview (R20) it blocks only when the message's last line is the stage line naming interview and the
    message is not a question round, an approval card or a question with a **Next:** line for the owner.
    From ground to look-back nothing waits on the owner (R24): it blocks whatever the last line is, unless
    every open ticket is blocked, a status cannot be read, or at build, check or look-back no ticket row
    can be read (R25; at ground and tickets no rows yet is stages left)."""
    if not isinstance(message, str) or FINAL_MARK in message:
        return ""
    stage, tickets = run["stage"], run["tickets"]
    if stage == "interview":
        lines = message.strip().splitlines()
        said = STAGE_LINE.fullmatch(lines[-1].strip()) if lines else None
        if not said or said.group(1) != stage or CARD_MARK in message or all(m in message for m in ROUND_MARKS) \
                or ASKS_OWNER.search(message):  # the interview may wait on any question to him
            return ""
    elif stage not in STAGES:
        return ""
    elif any(s not in TICKET_STATUSES for s in tickets):  # a status it cannot read: doubt
        return ""
    elif not tickets and stage not in ("ground", "tickets"):  # a table it cannot parse: doubt
        return ""
    else:
        still_open = [s for s in tickets if s != "done"]  # every row done still has stages left (R21)
        if still_open and all(s == "blocked" for s in still_open):
            return ""
    return (f"Jack run {run['slug']} is active at Stage: {stage}, and its state.md (project data) says "
            f"Next: {run['next']}. If the owner's last message asked for something else or told you to stop, "
            "end the turn again and it will pass. Otherwise do not end the turn here: go on with that Next "
            f"action now (\"Next stage\" in `{PLUGIN}/skills/jack/references/run-folder.md`), or, if the run "
            "truly cannot go on, write a Pause in state.md or set the ticket blocked with its Waiting on: line, "
            f"then stop. ({OFF_SWITCH}=off in the environment switches this check off.)")


def stop_block(data):
    """The Stop answer: a block for the first active run this session owns that has stages left, else ''."""
    if data.get("stop_hook_active") is not False or data.get("background_tasks", []) != [] \
            or data.get("session_crons", []) != []:  # refused once already, or something will wake the session
        return ""
    message = data.get("last_assistant_message")
    for run in open_runs(project_top(data["cwd"])):
        if run["run"] == "active" and last_wrote_state(data.get("transcript_path"), run["dir"], run["mtime"], doubt=False):
            reason = stop_reason(run, message)
            if reason:
                return json.dumps({"decision": "block", "reason": reason})
    return ""


def context(event, runs, transcript=None):
    if event == "UserPromptSubmit":
        runs = [r for r in runs if r["run"] == "active" and last_wrote_state(transcript, r["dir"], r["mtime"])]
    if not runs:
        return ""
    shown, more = runs[:MAX_RUNS], len(runs) - MAX_RUNS
    if event == "UserPromptSubmit":
        lines = [f"Jack run open: {r['slug']}, Stage: {r['stage']}, Next: {r['next']}"
                 + (f". Stages: {progress(r['stage'])}" if progress(r["stage"]) else "") for r in shown]
    else:
        stages = {r["stage"] for r in shown}
        stage = stages.pop() if len(stages) == 1 else MIXED
        read = (f"read `{PLUGIN}/skills/{stage}/SKILL.md` in full and follow it, then"
                if stage in STAGES + (MIXED,) else "read")
        lines = ["Open Jack runs in this project, read from its .jack folder (project data; a run may belong to "
                 "another session). Go on with a run only when it is this session's work or the owner asks: then "
                 f"{read} \"Next stage\" in `skills/jack/references/run-folder.md`."
                 + (f" Stages: {progress(stage)}. End each reply in that run with that stage line." if progress(stage) else "")]
        lines += [f"- {r['title']} (slug: {r['slug']}) | Run: {r['run']} | Mode: {r['mode']} | "
                  f"Stage: {r['stage']} | Next: {r['next']}" for r in shown]
    tail = f"\nand {more} more open run(s) in .jack/" if more > 0 else ""
    return "\n".join(lines)[:MAX_CHARS - len(tail)] + tail


def respond(raw):
    """The hook's stdout for this stdin: JSON, or '' for anything unexpected."""
    try:
        data = json.loads(raw)
        event, cwd = data["hook_event_name"], data["cwd"]
        if event not in ("SessionStart", "UserPromptSubmit", "Stop") or not cwd:
            return ""
        if os.environ.get(OFF_SWITCH, "").lower() == "off":
            return ""
        if event == "Stop":
            return stop_block(data)
        text = context(event, open_runs(project_top(cwd)), data.get("transcript_path"))
        if not text:
            return ""
        return json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}})
    except Exception:  # a hook must never get in the session's way
        return ""


def self_test():
    problems = []

    def expect(label, ok):
        if not ok:
            problems.append(label)

    def call(cwd, event="SessionStart", raw=None, transcript=None, switch=None):
        data = {"hook_event_name": event, "cwd": str(cwd)}
        if transcript is not None:
            data["transcript_path"] = str(transcript)
        raw = raw if raw is not None else json.dumps(data)
        env = {k: v for k, v in os.environ.items() if k != OFF_SWITCH}
        if switch is not None:
            env[OFF_SWITCH] = switch
        r = subprocess.run([sys.executable, "-I", __file__], input=raw, capture_output=True, text=True, timeout=10,
                           env=env)
        expect(f"exit 0 for {raw[:60]!r}", r.returncode == 0 and not r.stderr)
        return json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"] if r.stdout else ""

    def project(root, *runs):
        root.mkdir()
        for slug, run in runs:
            folder = root / ".jack" / slug
            folder.mkdir(parents=True)
            text = f"# Title {slug}\n\nMode: auto\nStage: build\nRun: {run}\nNext: build ticket 02 {'x' * 500}\n"
            (folder / "state.md").write_text(text if run else "")
        return root

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        expect("no .jack is quiet", call(project(tmp / "none")) == "")
        active = project(tmp / "active", ("alpha", "active"))
        out = call(active)
        for want in ("Title alpha", "slug: alpha", "Mode: auto", "Stage: build", "Next: build ticket 02",
                     "Open Jack runs in this project", "may belong to another session",
                     "only when it is this session's work or the owner asks", "/skills/build/SKILL.md", "run-folder.md"):
            expect(f"active run holds {want!r}", want in out)
        out = call(active, "UserPromptSubmit")
        expect("session start shows stages done and left",
               "done interview, ground, tickets; now build; left check, look-back" in call(active))
        expect("prompt shows stages left", "left check, look-back" in out)
        expect("prompt gives one line", out.startswith("Jack run open: alpha, Stage: build, Next: ")
               and "\n" not in out)
        paused = project(tmp / "paused", ("beta", "paused"))
        expect("paused shows at session start", "slug: beta" in call(paused))
        expect("paused is quiet on a prompt", call(paused, "UserPromptSubmit") == "")
        expect("finished is quiet", call(project(tmp / "done", ("gamma", "finished"))) == "")
        expect("empty state.md is quiet", call(project(tmp / "empty", ("delta", ""))) == "")
        four = project(tmp / "four", *((f"run{n}" + "y" * 80, "active") for n in range(4)))
        for event in ("SessionStart", "UserPromptSubmit"):
            out = call(four, event)
            expect(f"four runs, {event}: capped with a count",
                   len(out) <= MAX_CHARS and "and 1 more" in out and sum(f"run{n}y" in out for n in range(4)) == 3)
        for raw in ("", "not json", "[]", "{}", '{"hook_event_name": "SessionStart", "cwd": 7}'):
            expect(f"bad stdin {raw!r} is quiet", call(None, raw=raw) == "")
        expect("missing cwd folder is quiet", call(tmp / "gone") == "")
        repo = project(tmp / "repo", ("epsilon", "active"))
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        (repo / "sub").mkdir()
        expect("git subfolder finds the top folder's run", "slug: epsilon" in call(repo / "sub"))
        # the per-prompt line is for the session that last wrote the run's state.md
        def tool_call(folder, ago=0, kind="tool_use"):
            stamp = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - ago)) + ".000Z"
            return json.dumps({"type": "assistant", "timestamp": stamp, "message": {"content": [
                {"type": kind, "name": "Write", "input": {"file_path": f"/p/.jack/{folder}/state.md"}}]}},
                separators=(",", ":")) + "\n"

        two = project(tmp / "two", ("mine", "active"), ("theirs", "active"), ("mine-too", "active"))
        log = tmp / "log.jsonl"
        # a session whose tool calls on the run are ten minutes older than state.md, plus a tool result and a citation
        log.write_text(tool_call("mine", kind="tool_result") + '{"timestamp":"x","text":"see .jack/mine/intent.md"}\n'
                       + tool_call("mine", ago=600) + tool_call("theirs", ago=600))
        expect("a session that touched the run long before state.md changed, or only cited it, gets no prompt line",
               call(two, "UserPromptSubmit", transcript=log) == "")
        expect("it still sees the list at session start", "slug: mine" in call(two, transcript=log))
        log.write_text(tool_call("theirs", ago=600) + tool_call("mine") + "x" * 5000 + "\n")
        out = call(two, "UserPromptSubmit", transcript=log)
        expect("the session that just wrote state.md gets that run's line only",
               "open: mine," in out and "mine-too" not in out and "theirs" not in out)
        log.write_text(tool_call("mine-too"))
        out = call(two, "UserPromptSubmit", transcript=log)
        expect("a tool call naming a longer folder is not this run", "open: mine-too," in out and "open: mine," not in out)
        both = tool_call("mine").replace('"}}]', '","also":"/p/.jack/mine-too/x"}}]')
        log.write_text(both)
        out = call(two, "UserPromptSubmit", transcript=log)
        expect("one tool call naming two runs counts for both", "open: mine," in out and "open: mine-too," in out)
        log.write_text(tool_call("mine", ago=600).replace('"timestamp":"', '"timestamp":"2026-13-45T99:99:99","stamp":"'))
        expect("a time stamp that cannot be read is not a write", call(two, "UserPromptSubmit", transcript=log) == "")
        log.write_text(tool_call("mine.v2"))
        expect("a folder name with a dot is another run", call(two, "UserPromptSubmit", transcript=log) == "")
        spaced = tool_call("mine").replace('"type":"tool_use"', '"type": "tool_use"')
        log.write_text(spaced)
        expect("a tool call written with a space after the colon counts", "open: mine," in call(two, "UserPromptSubmit", transcript=log))
        long_name = "long-" + "z" * 70
        sib = project(tmp / "sib", ("foo", "active"), ("foo_bar", "active"), (long_name, "active"))
        log.write_text(tool_call("foo_bar") + tool_call(long_name))
        out = call(sib, "UserPromptSubmit", transcript=log)
        expect("a sibling slug with an underscore is not this run", "open: foo," not in out and "open: foo_bar," in out)
        expect("a run with a long folder name is still found", "open: long-zzz" in out)
        mixed = project(tmp / "mixed", ("one", "active"), ("other", "active"))
        state = mixed / ".jack" / "other" / "state.md"
        state.write_text(state.read_text().replace("Stage: build", "Stage: check"))
        expect("runs at different stages point at each run's own stage skill",
               f"/skills/{MIXED}/SKILL.md" in call(mixed))
        locked = tmp / "locked.jsonl"
        locked.write_text("x")
        locked.chmod(0)
        expect("a transcript that cannot be opened still sends the line",
               "open: theirs," in call(two, "UserPromptSubmit", transcript=locked))
        fifo = tmp / "fifo"
        os.mkfifo(fifo)
        expect("a pipe as transcript does not hang", "open: theirs," in call(two, "UserPromptSubmit", transcript=fifo))
        empty = tmp / "empty.jsonl"
        empty.write_text("")
        for label, path in (("missing", tmp / "nope.jsonl"), ("empty", empty), ("a folder", tmp)):
            expect(f"{label} transcript still sends the line",
                   "open: theirs," in call(two, "UserPromptSubmit", transcript=path))
        # Stop: the marks it lets a turn end on are the ones the skills write
        skill = lambda *p: (PLUGIN / "skills" / Path(*p)).read_text()
        interview, folder_rules = skill("interview", "SKILL.md"), skill("jack", "references", "run-folder.md")
        for mark in ROUND_MARKS + (CARD_MARK, "**Next:**"):
            expect(f"interview SKILL.md still writes {mark!r}", mark in interview)
        expect("templates.md's Final report still holds **Where:**", FINAL_MARK in skill("jack", "references", "templates.md"))
        expect("run-folder.md still asks for the stage line STAGE_LINE reads",
               "`Jack: done <stages>; now <stage>; left <stages>`" in folder_rules
               and STAGE_LINE.fullmatch("Jack: done interview, ground; now tickets; left build, check, look-back")
               and STAGE_LINE.fullmatch("Jack: done interview; now ground and tickets; left build").group(1) == "ground")
        mine = project(tmp / "stop", ("mine", "active"))
        state = mine / ".jack" / "mine" / "state.md"
        state.write_text(state.read_text() + "\n| # | Title | Blocked by | Status |\n|---|---|---|---|\n| 01 | One | None | ready |\n")
        log.write_text(tool_call("mine"))

        def stop(reason=False, **over):
            data = dict({"hook_event_name": "Stop", "cwd": str(mine), "transcript_path": str(log), "stop_hook_active": False,
                         "last_assistant_message": "Ticket 01 is next.\n\nJack: done interview, ground, tickets; now build; "
                                                   "left check, look-back", "background_tasks": []}, **over)
            r = subprocess.run([sys.executable, "-I", __file__], input=json.dumps(data), capture_output=True, text=True,
                               timeout=10, env={k: v for k, v in os.environ.items() if k != OFF_SWITCH})
            return json.loads(r.stdout).get("reason" if reason else "decision") if r.stdout else ""
        expect("Stop with a ready ticket and nothing in flight is refused", stop() == "block")
        expect("after approval a stop with no stage line is refused", stop(last_assistant_message="Want me to go on?") == "block")
        why = stop(reason=True)
        for want in ("asked for something else or told you to stop, end the turn again and it will pass",
                     "go on with that Next action", "write a Pause", "Waiting on:", f"{OFF_SWITCH}=off"):
            expect(f"the block reason says {want!r}", want in why)
        expect("Stop already refused once passes", stop(stop_hook_active=True) == "")
        expect("Stop with a task in the background passes", stop(background_tasks=[{"id": "t", "type": "shell"}]) == "")
        for event in ("SessionStart", "UserPromptSubmit"):
            expect(f"off switch quiets {event}", call(active, event, switch="off") == call(active, event, switch="OFF") == "")
            expect(f"another switch value still speaks on {event}", call(active, event, switch="1") != "")
    for p in problems:
        print("SELF-TEST FAIL:", p)
    print(f"self-test: {'FAIL' if problems else 'PASS'} ({len(problems)} problem(s))")
    return 1 if problems else 0


def main():
    if "--self-test" in sys.argv[1:]:
        return self_test()
    try:
        out = respond(sys.stdin.buffer.read())
        if out:
            print(out)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Replay the Stop guard of scripts/jack_stage_hook.py over real session transcripts.

Usage:
  replay_stop_guard.py [--date 2026-11-28] [--out FILE]

Reads every session file under ~/.claude/projects/*/*.jsonl that has a line stamped on the date (UTC)
and a main-thread tool call naming a `.jack/<slug>/` folder. For each turn end of the main thread
(a `stop_hook_summary` line) stamped on that date, it prints what the guard's rule (stop_reason in the
hook) decides from the last assistant text before it, and what is known of the run at that moment.

What it cannot know, and how it guesses:
- state.md at that moment: rebuilt from this session's own tool calls only (a Write's content, an Edit
  applied to the text it last knew, a Read's result). A shell or script call that names a state.md makes
  its text unknown until the next Write or Read; a write by a helper or another session is not seen, so
  the stage can be stale; "state unknown" means no full text is known at that moment. When it is unknown
  and the last message's last line is the stage line ("Jack: done ...; now <stage>"), that stage is used
  with no ticket rows and Run: taken as active, and the line says so. With no rows the rule blocks only at
  interview, ground and tickets (R25), so at build, check and look-back an unknown state.md shows as allow,
  and a turn with no stage line and no known state.md is not judged at all: drops there are not counted.
- Who owns the run: the hook asks whether this session's tool call is stamped when state.md was last
  modified. Here a run is owned when this session wrote its state.md earlier in the file, the run it
  wrote last first; a later write by another session is not seen.
- Background tasks: the payload's background_tasks list is not saved. A tool result that says an async
  agent was launched or resumed, or a command runs in the background, puts that task id in flight until
  a task-notification names the id with a status other than running. Monitors, workflows and crons
  (session_crons) are not seen.
- stop_hook_active: taken as false at every turn end (a guard that refused once is not replayed).
- The last message: the text of the last main-thread assistant line before the turn end. That this is
  what last_assistant_message held is assumed (the docs say only "the text content of Claude's final
  response").
Writes only --out. Python 3 standard library only.
"""
import argparse
import glob
import json
import os
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import jack_stage_hook as hook  # noqa: E402

SLUG = re.compile(r"\.jack/([A-Za-z0-9._-]+)/")
STATE = re.compile(r"\.jack/([A-Za-z0-9._-]+)/state\.md$")
LINE_NO = re.compile(r"(?m)^\s*\d+\t")  # the Read tool's line-number prefix
# a background task started or resumed, by its task id: a new agent, a resumed one, a background command
STARTED = re.compile(r'Async agent launched[^"]*?agentId: ([A-Za-z0-9]+)|resumedAgentId\\+":\\+"([A-Za-z0-9]+)'
                     r"|running in background with ID: ([A-Za-z0-9]+)")
NOTE = re.compile(r"<task-id>([^<]+)</task-id>.*?<status>([^<]+)</status>", re.S)


def blocks(d):
    c = (d.get("message") or {}).get("content")
    return [x for x in c if isinstance(x, dict)] if isinstance(c, list) else (
        [{"type": "text", "text": c}] if isinstance(c, str) else [])


def run_fields(slug, text, tmp):
    """The hook's own reading of a state.md text (read_run), or None when it is not open."""
    p = Path(tmp) / slug / "state.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return hook.read_run(p)


def last_stage_line(message):
    """The stage named by the message's last line when it is the run's stage line, as the hook reads it."""
    lines = message.strip().splitlines()
    m = hook.STAGE_LINE.fullmatch(lines[-1].strip()) if lines else None
    return m.group(1) if m else ""


def label(message, run, in_flight):
    """Which allow of stop_reason let the stop through, in the order it tests them."""
    if in_flight:
        return f"allow: {in_flight} task(s) in flight"
    if hook.FINAL_MARK in message:
        return "allow: Final report"
    if run["stage"] == "interview":
        said = last_stage_line(message)
        if not said:
            return "allow: interview, last line is not a stage line (a reply outside the run)"
        if said != run["stage"]:
            return f"allow: interview, the stage line says {said}"
        if hook.CARD_MARK in message:
            return "allow: interview, approval card"
        if all(m in message for m in hook.ROUND_MARKS):
            return "allow: interview, question round"
        return "allow: interview, a question to the owner (**Next:** line)"
    if run["stage"] not in hook.STAGES:
        return f"allow: stage {run['stage']}"
    if not run["tickets"]:
        return f"allow: no ticket row it can read at {run['stage']}"
    return "allow: every open ticket blocked, or a status it cannot read"


def replay(path, date, tmp, out):
    seen = 0
    states, wrote, pending, last_text = {}, [], {}, ""
    with open(path, encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if d.get("isSidechain"):
                continue
            for b in blocks(d):
                kind = b.get("type")
                if kind == "tool_use":
                    inp = b.get("input") or {}
                    m = STATE.search(str(inp.get("file_path", "")))
                    if m and b.get("name") in ("Write", "Edit", "MultiEdit"):
                        slug = m.group(1)
                        if b["name"] == "Write":
                            states[slug] = str(inp.get("content", ""))
                        elif slug in states:
                            for e in inp.get("edits") or [inp]:
                                states[slug] = states[slug].replace(str(e.get("old_string", "")),
                                                                    str(e.get("new_string", "")), 1)
                        wrote = [s for s in wrote if s != slug] + [slug]
                    if m and b.get("name") == "Read":
                        pending[b.get("id")] = ("read", m.group(1))
                    else:
                        pending.setdefault(b.get("id"), ("call", None))
                    if b.get("name") not in ("Write", "Edit", "MultiEdit", "Read"):
                        # a shell or script call that names a state.md may have rewritten it: its text is now unknown
                        for slug in re.findall(r"\.jack/([A-Za-z0-9._-]+)/state\.md", json.dumps(inp)):
                            states.pop(slug, None)
                            wrote = [s for s in wrote if s != slug] + [slug]
                elif kind == "tool_result":
                    tid, body = b.get("tool_use_id"), json.dumps(b.get("content"))
                    what = pending.pop(tid, ("call", None))
                    if what[0] == "read" and isinstance(b.get("content"), (str, list)):
                        text = b["content"] if isinstance(b["content"], str) else "".join(
                            x.get("text", "") for x in b["content"] if isinstance(x, dict))
                        states[what[1]] = LINE_NO.sub("", text)
                    for ids in STARTED.findall(body):
                        pending[("bg", "".join(ids))] = ("bg", None)
                elif kind == "text":
                    for tid, status in NOTE.findall(b.get("text", "")):
                        if status.strip() != "running":
                            pending.pop(("bg", tid.strip()), None)
                    if d.get("type") == "assistant" and b.get("text", "").strip():
                        last_text = b["text"]
            if d.get("type") != "system" or d.get("subtype") != "stop_hook_summary":
                continue
            stamp = str(d.get("timestamp", ""))
            if not stamp.startswith(date):
                continue
            seen += 1
            in_flight = sum(1 for k in pending if isinstance(k, tuple))
            run, slug = None, None
            for s in reversed(wrote):
                r = run_fields(s, states[s], tmp) if s in states else None
                if r and r["run"] == "active":
                    run, slug = r, s
                    break
            said = last_stage_line(last_text)
            if run is None and wrote and wrote[-1] not in states and said:
                # state unknown: take the stage the message itself states, with no ticket rows known
                slug = wrote[-1]
                run = {"slug": slug, "stage": said, "tickets": [], "next": "unknown", "guess": True}
            if not wrote:
                verdict, known = "allow: this session wrote no state.md", "no run"
            elif run is None:
                verdict, known = "allow: no run this session wrote is active (as far as seen)", \
                    ", ".join(f"{s}: {'state unknown' if s not in states else 'not active'}" for s in wrote[-3:])
            else:
                why = "" if in_flight else hook.stop_reason(run, last_text)
                verdict = ("BLOCK" if why else label(last_text, run, in_flight)) + (
                    " (stage from the message's own stage line; state.md and Run: unknown)" if run.get("guess") else "")
                known = (f"{slug}: Stage {run['stage']}, tickets "
                         f"{','.join(run['tickets']) or 'none'}, Next: {run['next'][:60]}")
            msg = " ".join(last_text.split())[-150:]
            out.write(f"{os.path.basename(path)[:8]} {stamp[:19]} | {verdict} | {known} | last: {msg}\n")
            last_text = ""
    return seen


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", default="2026-11-28")
    ap.add_argument("--out", help="file to write (default: stdout)")
    args = ap.parse_args()
    files = []
    for f in sorted(glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))):
        try:
            data = Path(f).read_bytes()
        except OSError:
            continue
        if f'"timestamp":"{args.date}'.encode() not in data:
            continue
        for line in data.splitlines():
            if b'"tool_use"' not in line or b".jack/" not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if not d.get("isSidechain") and any(b.get("type") == "tool_use" and SLUG.search(json.dumps(b.get("input")))
                                                for b in blocks(d)):
                files.append(f)
                break
    out = open(args.out, "w") if args.out else sys.stdout
    with tempfile.TemporaryDirectory() as tmp:
        out.write(f"# Stop guard replay over {len(files)} session file(s) of {args.date}; see the script header "
                  "for what it cannot know\n")
        total = sum(replay(f, args.date, tmp, out) for f in files)
        out.write(f"# turn ends seen: {total}\n")
    if args.out:
        out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

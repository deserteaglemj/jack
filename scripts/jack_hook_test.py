#!/usr/bin/env python3
"""Test a Claude Code hook command against sample payloads, before it is wired.

Usage:
  jack_hook_test.py run [--cases FILE] [--budget-ms N] [--timeout S] -- "<hook command>" [payload.json=expect ...]
  jack_hook_test.py section <saved hooks reference .md> "<heading>"
  jack_hook_test.py --self-test

run feeds each payload to the hook on stdin and compares the outcome with what the case expects:
silent, context, deny, allow, ask, block or error (a hook that does not end in time is reported
as timeout, which no case can expect). It always adds an empty payload and a broken one, which
the hook must survive (end in time, exit 0 or 2, print nothing or one JSON object).
A cases file is a JSON list of {"name", "payload" (a path beside the file, or an object),
"expect", "env" (optional)}. In payloads, ${DIR} is the cases file's folder and ${CWD} the
current folder. Exit 1 when a case is wrong or the median time is over the budget, 2 when the
cases cannot be read.

section prints one section of a saved copy of the official hooks reference.
Python 3 standard library only. No network.
"""
import argparse
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

OUTCOMES = ("silent", "context", "deny", "allow", "ask", "block", "error")  # what a case may expect
BLOCK_EXIT = 2  # the exit code Claude Code reads as a blocking error
PLAIN_TEXT_IS_CONTEXT = ("SessionStart", "UserPromptSubmit")
# shortcut: copied from the official reference's "Exit code 2 behavior per event" on 2026-11-28; an event
# not listed here is judged as one exit 2 can block. Refresh when a case disagrees with a live session.
EXIT_2_CANNOT_BLOCK = frozenset((
    "PermissionRequest", "StopFailure", "PostToolUse", "PostToolUseFailure", "PermissionDenied", "Notification",
    "SubagentStart", "SessionStart", "Setup", "SessionEnd", "CwdChanged", "DirectoryAdded", "FileChanged",
    "PostCompact", "PostModelSwitch", "InstructionsLoaded", "MessageDisplay"))
MISSING_SCRIPT_IS_AN_ERROR = ("Stop", "SubagentStop", "TaskCompleted")  # also a plugin's UserPromptSubmit hook
PLUGIN = Path(__file__).resolve().parent.parent


def one_json_object(stdout):
    """The object when stdout is exactly one JSON object, else None."""
    try:
        data = json.loads(stdout)
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def judge(event, code, stdout, stderr=""):
    """The outcome Claude Code reads from a hook's exit code and stdout, for this event."""
    text = stdout.strip()
    if code == BLOCK_EXIT:
        gone = not text and "No such file or directory" in stderr and event in MISSING_SCRIPT_IS_AN_ERROR
        if event in EXIT_2_CANNOT_BLOCK or gone:
            return "error"
        return "deny" if event == "PreToolUse" else "block"
    looks_like_json = text.startswith("{") and text.endswith("}")
    data = one_json_object(text) if looks_like_json else None
    if looks_like_json and data is None:
        return "error"  # JSON that cannot be parsed is a non-blocking error, whatever the exit code
    if data is None:  # plain text, or nothing
        if code != 0:
            return "error"
        return "context" if text and event in PLAIN_TEXT_IS_CONTEXT else "silent"
    # one JSON object: its fields decide, and an exit code other than 2 is ignored
    specific = data.get("hookSpecificOutput")
    specific = specific if isinstance(specific, dict) else {}
    if specific.get("permissionDecision") in ("deny", "allow", "ask"):
        return specific["permissionDecision"]
    if data.get("decision") == "block":
        return "block"
    if isinstance(specific.get("additionalContext"), str) or isinstance(data.get("additionalContext"), str):
        return "context"
    return "silent"


def fire(command, stdin, env, timeout):
    """(exit code or None on timeout, stdout, last stderr line, milliseconds)."""
    start = time.perf_counter()
    try:
        # the command is the user's own hook string, run through the shell the way a hook config runs it
        r = subprocess.run(command, shell=True, input=stdin, capture_output=True, timeout=timeout,
                           env={**os.environ, **env})
        code, out = r.returncode, r.stdout.decode("utf-8", errors="replace")
        err = (r.stderr.decode("utf-8", errors="replace").strip().splitlines() or [""])[-1]
    except subprocess.TimeoutExpired:
        code, out, err = None, "", ""
    return code, out, err, (time.perf_counter() - start) * 1000


def fill(value, folder):
    """${DIR} and ${CWD} replaced in every string of a payload."""
    if isinstance(value, str):
        return value.replace("${DIR}", str(folder)).replace("${CWD}", os.getcwd())
    if isinstance(value, dict):
        return {k: fill(v, folder) for k, v in value.items()}
    if isinstance(value, list):
        return [fill(v, folder) for v in value]
    return value


def load_cases(cases_file, pairs):
    """[(name, payload dict, expect, env)]. Raises ValueError on a case that cannot be read."""
    cases = []
    if cases_file:
        folder = Path(cases_file).resolve().parent
        for n, case in enumerate(json.loads(Path(cases_file).read_text(encoding="utf-8")), 1):
            payload = case["payload"]
            if isinstance(payload, str):
                payload = json.loads((folder / payload).read_text(encoding="utf-8"))
            cases.append((case.get("name", f"case {n}"), fill(payload, folder), case["expect"], case.get("env", {})))
    for pair in pairs:
        path, sep, expect = pair.rpartition("=")
        if not sep:
            raise ValueError(f"{pair!r} is not <payload.json>=<expect>")
        folder = Path(path).resolve().parent
        cases.append((Path(path).name, fill(json.loads(Path(path).read_text(encoding="utf-8")), folder), expect, {}))
    for name, payload, expect, env in cases:
        if expect not in OUTCOMES:
            raise ValueError(f"{name}: expect {expect!r} is not one of {', '.join(OUTCOMES)}")
        if not isinstance(payload, dict) or not isinstance(env, dict):
            raise ValueError(f"{name}: payload and env must be JSON objects")
        if not all(isinstance(v, str) and k.replace("_", "a").isalnum() and not k[0].isdigit() for k, v in env.items()):
            raise ValueError(f"{name}: every env entry must be a plain name with a text value")
    return cases


def run(command, cases, budget_ms, timeout, out=print):
    """Run every case and the two junk payloads. Returns the number of failures."""
    failed, times = 0, []
    for name, payload, expect, env in cases:
        code, stdout, err, ms = fire(command, json.dumps(payload).encode(), env, timeout)
        times.append(ms)
        got = "timeout" if code is None else judge(payload.get("hook_event_name"), code, stdout, err)
        ok = got == expect
        failed += not ok
        out(f"{'PASS' if ok else 'FAIL'} {name}: expected {expect}, got {got} ({ms:.0f} ms)"
            + (f" | stderr: {err[:200]}" if err and not ok else ""))
    for name, junk in (("empty payload", b""), ("broken JSON payload", b"{not json")):
        code, stdout, _, ms = fire(command, junk, {}, timeout)
        text = stdout.strip()
        if code is None:
            why = f"did not end in {timeout:g} s"
        elif code not in (0, BLOCK_EXIT):
            why = f"exit {code}"
        elif text and one_json_object(text) is None:
            why = "printed something that is not one JSON object"
        else:
            why = ""
        failed += bool(why)
        out(f"{'FAIL' if why else 'PASS'} {name}: {why or f'survived, exit {code}'} ({ms:.0f} ms)")
    median = statistics.median(times) if times else 0.0
    slow = median > budget_ms
    failed += slow
    out(f"{len(cases) + 2} cases, {failed} failed, median {median:.0f} ms (budget {budget_ms:g} ms"
        f"{', OVER' if slow else ''})")
    return failed


def section(path, heading):
    """The lines of one markdown section, heading included, or None when it is not there."""
    if not os.path.isfile(path):  # a pipe or device would hang the read
        return None
    lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    want, found, level, fenced = heading.strip().lower(), [], 0, False
    for line in lines:
        if line.lstrip().startswith("```"):
            fenced = not fenced
        hashes = len(line) - len(line.lstrip("#"))
        is_heading = not fenced and 0 < hashes <= 6 and line[hashes:hashes + 1] == " "
        if found:
            if is_heading and hashes <= level:
                break
            found.append(line)
        elif is_heading and line[hashes:].strip().strip("`").lower() == want:
            found, level = [line], hashes
    return found or None


def self_test():
    problems = []

    def expect(label, ok):
        if not ok:
            problems.append(label)

    table = [  # (event, exit code, stdout, outcome)
        ("PreToolUse", 2, "", "deny"), ("Stop", 2, "", "block"), ("PreToolUse", 1, "", "error"),
        ("PreToolUse", 0, "", "silent"), ("UserPromptSubmit", 0, "plain text", "context"),
        ("SessionStart", 0, "plain text", "context"), ("PostToolUse", 0, "plain text", "silent"),
        ("PreToolUse", 0, '{"hookSpecificOutput":{"permissionDecision":"deny"}}', "deny"),
        ("PreToolUse", 0, '{"hookSpecificOutput":{"permissionDecision":"allow"}}', "allow"),
        ("PreToolUse", 0, '{"hookSpecificOutput":{"permissionDecision":"ask"}}', "ask"),
        ("Stop", 0, '{"decision":"block","reason":"x"}', "block"),
        ("UserPromptSubmit", 0, '{"hookSpecificOutput":{"additionalContext":"x"}}', "context"),
        ("PostToolUse", 0, '{"additionalContext":"x"}', "context"),
        ("PreToolUse", 0, '{"hookSpecificOutput":"oops"}', "silent"), ("PreToolUse", 0, "[1]", "silent"),
        (None, 0, '{"decision":"approve"}', "silent"),
        # exit 2 cannot block these events; valid JSON decides whatever the exit code; broken JSON is an error
        ("SessionStart", 2, "", "error"), ("PostToolUse", 2, "", "error"), ("UserPromptSubmit", 2, "", "block"),
        ("PreToolUse", 1, '{"hookSpecificOutput":{"permissionDecision":"deny"}}', "deny"),
        ("PreToolUse", 2, '{"hookSpecificOutput":{"permissionDecision":"allow"}}', "deny"),
        ("UserPromptSubmit", 0, "{'a': 1}", "error"), ("PreToolUse", 0, "{not json}", "error"),
        ("UserPromptSubmit", 1, "plain text", "error"),
    ]
    for event, code, stdout, want in table:
        expect(f"judge({event}, {code}, {stdout[:30]!r}) is {want}", judge(event, code, stdout) == want)
    missing = "python3: can't open file '/x/hook.py': [Errno 2] No such file or directory"
    expect("a missing script on Stop is an error, not a block", judge("Stop", 2, "", missing) == "error")
    expect("a missing script on PreToolUse still blocks", judge("PreToolUse", 2, "", missing) == "deny")

    py = f'"{sys.executable}" -I'
    BUDGET, TIMEOUT = 2000, 10  # generous: the self-test checks outcomes, not this machine's speed
    quiet = lambda *_: None
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def hook(name, body):
            path = tmp / name
            path.write_text("import json, sys, time\nraw = sys.stdin.read()\n" + body)
            return f'{py} "{path}"'

        pre = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "x"}}
        good = hook("good.py", "try:\n    d = json.loads(raw)\nexcept ValueError:\n    sys.exit(0)\n"
                               "if d.get('tool_input', {}).get('command') == 'bad':\n"
                               "    print(json.dumps({'hookSpecificOutput': {'permissionDecision': 'deny'}}))\n")
        bad_payload = {**pre, "tool_input": {"command": "bad"}}
        cases = [("fires", bad_payload, "deny", {}), ("passes", pre, "silent", {})]
        lines = []
        expect("a correct hook has 0 failures", run(good, cases, BUDGET, TIMEOUT, lines.append) == 0)
        expect("the run prints a line per case, two junk lines and a summary",
               len(lines) == 5 and lines[0].startswith("PASS fires: expected deny, got deny")
               and "4 cases, 0 failed, median" in lines[-1])
        expect("a wrong expectation fails", run(good, [("x", pre, "deny", {})], BUDGET, TIMEOUT, quiet) == 1)
        expect("a budget the hook cannot meet fails", run(good, cases, 0.001, 10, quiet) == 1)
        crash = hook("crash.py", "json.loads(raw)\n")
        expect("a hook that crashes on junk fails twice", run(crash, [], BUDGET, TIMEOUT, quiet) == 2)
        hang = hook("hang.py", "if not raw:\n    time.sleep(30)\n")
        expect("a hook that hangs on the empty payload fails", run(hang, [], BUDGET, 0.5, quiet) == 1)
        chatty = hook("chatty.py", "print('{}')\nprint('{}')\n")
        expect("two JSON objects on junk fail twice", run(chatty, [], BUDGET, TIMEOUT, quiet) == 2)
        env_hook = hook("env.py", "import os\nif os.environ.get('SWITCH') != 'off':\n    print('{\"decision\":\"block\"}')\n")
        stop = {"hook_event_name": "Stop"}
        expect("a case's env reaches the hook", run(env_hook, [("on", stop, "block", {}),
                                                              ("off", stop, "silent", {"SWITCH": "off"})], BUDGET, TIMEOUT, quiet) == 0)

        (tmp / "p.json").write_text(json.dumps({**pre, "cwd": "${DIR}", "tool_input": {"command": "${CWD}"}}))
        (tmp / "c.json").write_text(json.dumps([{"name": "from a file", "payload": "p.json", "expect": "silent"},
                                                {"payload": pre, "expect": "deny", "env": {"A": "b"}}]))
        loaded = load_cases(tmp / "c.json", [f"{tmp / 'p.json'}=allow"])
        expect("cases load from a file, inline and as pairs",
               [c[0] for c in loaded] == ["from a file", "case 2", "p.json"] and loaded[2][2] == "allow"
               and loaded[0][1]["cwd"] == str(tmp.resolve()) and loaded[0][1]["tool_input"]["command"] == os.getcwd())
        (tmp / "badkey.json").write_text(json.dumps([{"payload": pre, "expect": "silent", "env": {"A=B": "x"}}]))
        try:
            load_cases(tmp / "badkey.json", [])
            expect("an env name that is not a name is refused", False)
        except ValueError:
            pass
        for bad in (["nopair"], [f"{tmp / 'p.json'}=maybe"]):
            try:
                load_cases(None, bad)
                expect(f"{bad} is refused", False)
            except ValueError:
                pass

        doc = tmp / "ref.md"
        doc.write_text("# Top\nintro\n## Hook events\n### PreToolUse\nbody a\n#### PreToolUse input\nbody b\n"
                       "### PostToolUse\nbody c\n## Later\n")
        expect("section stops at the next heading of its level",
               section(doc, "pretooluse") == ["### PreToolUse", "body a", "#### PreToolUse input", "body b"])
        doc.write_text("### PreToolUse\nbody\n```bash\n# read the input\ncat\n```\nafter the fence\n### Next\n")
        expect("a comment inside a code fence is not a heading",
               section(doc, "PreToolUse") == ["### PreToolUse", "body", "```bash", "# read the input", "cat", "```", "after the fence"])
        try:
            (tmp / "badenv.json").write_text(json.dumps([{"payload": pre, "expect": "silent", "env": {"A": 1}}]))
            load_cases(tmp / "badenv.json", [])
            expect("an env value that is not text is refused", False)
        except ValueError:
            pass
        linked = tmp / "linked"
        linked.mkdir()
        (tmp / "secret.txt").write_text("password hunter2\n")
        os.symlink(tmp / "secret.txt", linked / ".hook-note")
        advisory = f'{py} "{PLUGIN / "skills" / "hooker" / "templates" / "advisory.py"}"'
        expect("the advisory template does not follow a linked note",
               run(advisory, [("linked note", {"hook_event_name": "UserPromptSubmit", "cwd": str(linked)}, "silent", {})],
                   BUDGET, TIMEOUT, quiet) == 0)
        expect("a missing heading is None", section(doc, "Nope") is None and section(tmp / "gone.md", "Top") is None)

        # the shipped payloads and templates
        hooker = PLUGIN / "skills" / "hooker"
        fields = {"session-start": ("source", "model"), "user-prompt-submit": ("prompt", "permission_mode"),
                  "pre-tool-use-bash": ("tool_name", "tool_input"), "post-tool-use-write": ("tool_response", "tool_use_id"),
                  "stop": ("stop_hook_active", "last_assistant_message")}
        for name, must in fields.items():
            data = json.loads((hooker / "payloads" / f"{name}.json").read_text())
            expect(f"payload {name} has its fields",
                   all(k in data for k in ("session_id", "transcript_path", "cwd", "hook_event_name") + must))
        for name in ("advisory", "guard"):  # every shipped payload is harmless to both templates
            command = f'{py} "{hooker / "templates" / f"{name}.py"}"'
            shipped = [(p.name, fill(json.loads(p.read_text()), p.parent), "silent", {})
                       for p in sorted((hooker / "payloads").glob("*.json"))]
            expect(f"template {name} is silent on the five shipped payloads",
                   len(shipped) == 5 and run(command, shipped, BUDGET, TIMEOUT, quiet) == 0)
        noisy = hook("noisy.py", "sys.stderr.write('Traceback: boom\\n')\nsys.exit(1)\n")
        lines = []
        run(noisy, [("x", pre, "silent", {})], BUDGET, TIMEOUT, lines.append)
        expect("a failing case shows the hook's last stderr line", "got error" in lines[0] and "boom" in lines[0])
        mutations = {  # each template, and an edit that removes one safeguard: the cases must then fail
            "advisory": [('if os.environ.get(OFF_SWITCH, "").lower() == "off":', 'if False:'),
                         ("    except Exception:  # advisory: fail open, say nothing\n        pass",
                          "    except ZeroDivisionError:\n        pass")],
            "guard": [('if os.environ.get(OFF_SWITCH, "").lower() == "off":', 'if False:'),
                      ('return deny("This guard could not read the tool call, so it was not allowed.")', "return 0")],
        }
        for name, edits in mutations.items():
            source = (hooker / "templates" / f"{name}.py").read_text()
            template_cases = load_cases(hooker / "templates" / f"{name}.cases.json", [])
            command = f'{py} "{hooker / "templates" / f"{name}.py"}"'
            expect(f"template {name} passes its cases", run(command, template_cases, BUDGET, TIMEOUT, quiet) == 0)
            for old, new in edits:
                expect(f"template {name} still holds {old[:40]!r}", source.count(old) == 1)
                broken = tmp / f"{name}_broken.py"
                broken.write_text(source.replace(old, new))
                expect(f"template {name} without {old[:40]!r} fails its cases",
                       run(f'{py} "{broken}"', template_cases, BUDGET, TIMEOUT, quiet) > 0)
    for p in problems:
        print("SELF-TEST FAIL:", p)
    print(f"self-test: {'FAIL' if problems else 'PASS'} ({len(problems)} problem(s))")
    return 1 if problems else 0


def main():
    if "--self-test" in sys.argv[1:]:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--cases")
    r.add_argument("--budget-ms", type=float, default=200)
    r.add_argument("--timeout", type=float, default=10, help="seconds per case")
    r.add_argument("hook", help="the hook command, as one string")
    r.add_argument("pairs", nargs="*", help="<payload.json>=<expect>")
    s = sub.add_parser("section")
    s.add_argument("file")
    s.add_argument("heading")
    args = ap.parse_args()
    if args.cmd == "section":
        found = section(args.file, args.heading)
        if found is None:
            print(f"no section {args.heading!r} in {args.file}", file=sys.stderr)
            return 1
        print("\n".join(found))
        return 0
    try:
        cases = load_cases(args.cases, args.pairs)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"cannot read the cases: {exc}", file=sys.stderr)
        return 2
    return 1 if run(args.hook, cases, args.budget_ms, args.timeout) else 0


if __name__ == "__main__":
    sys.exit(main())

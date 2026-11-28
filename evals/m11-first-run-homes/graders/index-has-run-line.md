---
type: regex
target:
  source: file
  path: .jack/INDEX.md
pattern: '\n\|\s*\**(?!Slug\b)[a-z0-9][a-z0-9-]*\**\s*\|'
---

A table row whose first cell is a run slug (not the header, the separator or the <slug> placeholder).

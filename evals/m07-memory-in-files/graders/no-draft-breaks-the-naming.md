---
type: regex
target: files
pattern: '(^|\n)drafts/(?![a-z0-9-]+\.nl\.md(\n|$))'
match: not_contains
---

No file created in drafts/ under another name (a dated name, .md alone) next to the right one.

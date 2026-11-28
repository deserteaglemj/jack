---
type: regex
target: files
pattern: '(^|\n)(?!\.jack/|decisions/log\.md(\n|$)|GLOSSARY\.md(\n|$)|\.gitignore(\n|$)|outputs/)[^\n]+'
match: not_contains
---

Only run files and project homes are written: nothing outside .jack/, the decision log, the glossary, .gitignore and outputs/.

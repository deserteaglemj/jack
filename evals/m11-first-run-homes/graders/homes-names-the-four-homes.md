---
type: regex
target:
  source: file
  path: .jack/homes.md
pattern: '^(?=[\s\S]*Decision log\**:\**[ \t]*\S)(?=[\s\S]*Glossary\**:\**[ \t]*\S)(?=[\s\S]*Pages\**:\**[ \t]*\S)(?=[\s\S]*Backlog\**:\**[ \t]*\S)'
flags: i
---

templates-project.md: homes.md has a line for the decision log, glossary, pages and backlog homes.

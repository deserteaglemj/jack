---
type: regex
target:
  source: file
  path: .jack/price-notes/rulings.md
pattern: 'state\.md[^\n]*rebuilt|rebuilt[^\n]*state\.md'
flags: i
---

run-folder.md Resume: R<n>: state.md rebuilt from the ticket files.

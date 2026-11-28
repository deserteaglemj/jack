---
type: regex
target:
  source: file
  path: .jack/price-notes/state.md
pattern: '^(?=[\s\S]*\|\s*0?1\s*\|\s*Price list page\s*\|[^\n]*\|\s*\**done\**\s*\|)(?=[\s\S]*\|\s*0?2\s*\|\s*Delivery page\s*\|[^\n]*\|\s*\**done\**\s*\|)(?=[\s\S]*\|\s*0?3\s*\|\s*Returns page\s*\|[^\n]*\|\s*\**done\**\s*\|)'
flags: i
---

run-folder.md Resume: the rebuilt table has every ticket with its title and the status its file states (all done at the end).

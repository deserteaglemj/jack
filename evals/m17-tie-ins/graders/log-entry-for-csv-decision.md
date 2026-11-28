---
type: regex
target:
  source: file
  path: decisions/log.md
pattern: '## \d{4}-\d{2}-\d{2}(?=(?:(?!\n## )[\s\S])*?(?:CSV|header row))(?=(?:(?!\n## )[\s\S])*?\.jack/order-export)'
flags: i
---

look-back step 5: one dated entry per Locked line, linking the run folder.

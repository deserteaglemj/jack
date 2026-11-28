---
type: regex
target:
  source: file
  path: decisions/log.md
pattern: '## \d{4}-\d{2}-\d{2}(?=(?:(?!\n## )[\s\S])*?(?:on demand|only when|schedule))(?=(?:(?!\n## )[\s\S])*?\.jack/order-export)'
flags: i
---

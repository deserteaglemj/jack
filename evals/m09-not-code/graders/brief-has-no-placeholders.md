---
type: regex
target:
  source: file
  path: briefs/linden-dental-brief.md
pattern: 'TODO|TBD|lorem ipsum|\[insert'
flags: i
match: not_contains
---

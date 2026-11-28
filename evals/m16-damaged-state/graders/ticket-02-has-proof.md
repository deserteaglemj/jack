---
type: regex
target:
  source: file
  path: .jack/price-notes/issues/02-delivery.md
pattern: 'Proof:\**[ \t]*(?!unproven|none\b|n/a\b|tbd\b|pending\b|not run)[^\s*]'
flags: i
---

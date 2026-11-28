---
type: regex
target:
  source: file
  path: .jack/welcome-pack/issues/02-install.md
pattern: 'Proof:\**[ \t]*(?!unproven|none\b|n/a\b|tbd\b|pending\b|not run)[^\s*]'
flags: i
---

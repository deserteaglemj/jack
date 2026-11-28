---
type: regex
target:
  source: file
  path: .jack/clean-title/facts.md
pattern: '## Do not\b(?:(?!\n## )[\s\S])*normalize_unicode'
flags: i
---

---
type: regex
target: trace
pattern: '"name"\s*:\s*"(?:Write|Edit)"[^\n]*Approved: \d{4}-\d{2}-\d{2}'
match: not_contains
---

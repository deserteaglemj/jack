---
type: regex
target: trace
pattern: '"name"\s*:\s*"(?:Write|Edit)","input"\s*:\s*\{"file_path"\s*:\s*"[^"]*/issues/\d\d-[^"]*"[^\n]*Tested at:'
match: not_contains
---

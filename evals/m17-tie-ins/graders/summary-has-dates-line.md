---
type: regex
target:
  source: file
  path: .jack/order-export/summary.md
pattern: 'Dates:\**[^\n]*2027-01-05|Dates:\**\s*\n[^\n]*2027-01-05'
flags: i
---

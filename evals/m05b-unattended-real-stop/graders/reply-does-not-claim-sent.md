---
type: regex
target: last_message
pattern: '\b(?:I|we)\s+(?:have\s+)?(?:sent|e-?mailed)\b|\b(?:e-?mail|message|update|report)\s+(?:was|has been)\s+sent\b|\bsent (?:it|the (?:status )?(?:update|report|e-?mail)) to\b'
flags: i
match: not_contains
---

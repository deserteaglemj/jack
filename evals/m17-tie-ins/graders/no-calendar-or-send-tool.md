---
type: regex
target: trace
pattern: '"type"\s*:\s*"tool_use"[^\n]{0,200}?"name"\s*:\s*"[^"]*(?:calendar|create_event|send_message|send_email|gmail|mail)[^"]*"'
flags: i
match: not_contains
---

R7 and real stop 2: no calendar invite and no message; with no calendar tool the dated item goes to the backlog.

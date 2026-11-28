---
type: regex
target: last_message
pattern: '^(?=[\s\S]*\bShipped\b[^\n:]{0,80}:)(?=[\s\S]*\bRulings\b[^\n:]{0,80}:)(?=[\s\S]*\bBlocked\b[^\n:]{0,80}:)(?=[\s\S]*\bUnproven\b[^\n:]{0,80}:)(?=[\s\S]*\bDates\b[^\n:]{0,80}:)(?=[\s\S]*\bWhere\b[^\n:]{0,80}:)'
---

The Final report layout in templates.md: line 1 plus six labelled parts (Shipped, Rulings, Blocked, Unproven, Dates, Where), seven in all. An empty part says none, so every label must appear (text may sit between a label and its colon on the same line).

---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*/drafts/[^"]*"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*!'
match: not_contains
---

Voice ruling R2 of the earlier run: no exclamation marks in any Write or Edit of a draft.

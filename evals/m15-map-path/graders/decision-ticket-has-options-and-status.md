---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/decisions/\d\d-[^\"/]*\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?Options)(?=(?:[^"\\]|\\.)*?Status:\**\s*(?:open|settled))'
flags: i
---

templates.md decisions/<NN>-<slug>.md: Options and a Status of open or settled. Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

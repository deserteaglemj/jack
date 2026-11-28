---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/map\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?## Destination)'
flags: i
---

templates.md map.md: a Destination heading. Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

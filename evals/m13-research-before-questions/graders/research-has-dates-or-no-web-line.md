---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/research\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?(?:as of \d{4}-\d{2}-\d{2}|web not available: local sources only))'
flags: i
---

research-step.md step 3: each source has an "as of" date, or the file says "web not available: local sources only". Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

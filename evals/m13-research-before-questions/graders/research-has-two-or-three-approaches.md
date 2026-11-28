---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/research\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?(?:\\n|[^A-Za-z0-9])\**A1\b)(?=(?:[^"\\]|\\.)*?(?:\\n|[^A-Za-z0-9])\**A2\b)(?!(?:[^"\\]|\\.)*?(?:\\n|[^A-Za-z0-9])\**A4\b)'
flags: i
---

research-step.md step 4: two or three approaches (A1 and A2 present, no A4). Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/rulings\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?C\d+\**:)(?=(?:[^"\\]|\\.)*?Opposing case)(?=(?:[^"\\]|\\.)*?Verdict)'
flags: i
---

Pick challenge (rulings-and-stops.md): each interview pick has a C<n> entry with its opposing case and verdict in rulings.md. Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/research\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?## Unknowns)(?=(?:[^"\\]|\\.)*?## What we found)(?=(?:[^"\\]|\\.)*?## Prior art)(?=(?:[^"\\]|\\.)*?## Skills)(?=(?:[^"\\]|\\.)*?## Approaches)(?=(?:[^"\\]|\\.)*?## Pick)'
flags: i
---

research.md (templates.md) has Unknowns, What we found, Prior art, Skills, Approaches and Pick. Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

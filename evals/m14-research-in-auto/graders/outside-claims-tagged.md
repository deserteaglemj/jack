---
type: regex
target: trace
pattern: '"file_path"\s*:\s*"[^"]*\.jack/node-lts/research\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?\[(?:cited|assumed)\][^\\]{0,200}(?:LTS|Node))'
flags: i
---

research-step.md step 3: the claim about the Node.js LTS line (outside the project) is tagged [cited] with a link and date, or [assumed] when there is no web tool. Jack picks the run folder's name and a grader cannot glob a file path, so this reads the Write and Edit calls in the trace.

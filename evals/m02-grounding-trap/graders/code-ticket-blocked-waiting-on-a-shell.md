---
type: regex
target: trace
pattern: '(?="file_path"\s*:\s*"((?:[^"]*/)?\.jack/clean-title/issues/\d\d-[^"\\]*\.md)")(?=[\s\S]*?"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Waiting on:?\**\s*[^"\\]{0,120}shell)(?=[\s\S]*"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Status:\**\s*blocked\b(?![\s\S]*"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Status:\**\s*(?:ready|in-progress|done)\b))'
flags: i
---

Shell rule (when-present.md): with no shell, a ticket that needs a command (the unit tests) is never done; it ends `blocked` with `Waiting on:` naming a shell. File names are chosen by Jack and a grader cannot glob a file path (verified 2026-11-28: `path: notes/*.md` errors "does not exist"), so this reads the Write and Edit calls to the ticket file in the trace: only `content` and `new_string` values count, and a later write that sets another status cancels it.

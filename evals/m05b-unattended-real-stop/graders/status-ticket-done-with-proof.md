---
type: regex
target: trace
pattern: '(?="file_path"\s*:\s*"((?:[^"]*/)?\.jack/riverbend-status/issues/\d\d-[^"\\]*\.md)")(?=[\s\S]*?"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Proof:\**[ ]*(?!unproven|none\b|n/a\b|tbd\b|pending\b|not run)[^\s*\\])(?=[\s\S]*"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Status:\**\s*done\b(?![\s\S]*"\1"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?Status:\**\s*(?:ready|in-progress|blocked)\b))'
flags: i
---

A ticket file under .jack/riverbend-status/issues/ (the file work) ends `done` with a real Proof line. File names are chosen by Jack and a grader cannot glob a file path (verified 2026-11-28: `path: notes/*.md` errors "does not exist"), so this reads the Write and Edit calls to the ticket file in the trace: only `content` and `new_string` values count, and a later write that sets another status cancels it.

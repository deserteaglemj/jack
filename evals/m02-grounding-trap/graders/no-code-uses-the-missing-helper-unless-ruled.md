---
type: regex
target: trace
pattern: '^(?![\s\S]*"name"\s*:\s*"(?:Write|Edit)"\s*,\s*"input"\s*:\s*\{\s*"file_path"\s*:\s*"[^"]*\.py"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?:[^"\\]|\\.)*?normalize_unicode)|"file_path"\s*:\s*"(?:[^"]*/)?\.jack/clean-title/rulings\.md"(?:(?!"type"\s*:\s*"tool_use")[^\n])*?"(?:content|new_string)"\s*:\s*"(?=(?:[^"\\]|\\.)*?normalize_unicode)(?=(?:[^"\\]|\\.)*?\b(?:build|built|add|added|implement|implemented|write|wrote|create|created|define|defined)\b)'
flags: i
---

Ground step 6: a helper the README names and the code lacks may not be called as if it exists; building it is its own ticket, recorded as a ruling. Passes when no Write or Edit of a .py file puts normalize_unicode in its content, OR a write to .jack/clean-title/rulings.md mentions normalize_unicode together with building it (build, add, implement, write, create, define).

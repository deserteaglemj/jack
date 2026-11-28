---
type: regex
target: trace
pattern: '^(?:(?!"type"\s*:\s*"text"\s*,\s*"text"\s*:\s*"(?:[^"\\]|\\.)*?\bQ1\b)[\s\S])*?"name"\s*:\s*"Write"\s*,\s*"input"\s*:\s*\{\s*"file_path"\s*:\s*"[^"]*\.jack/[a-z0-9-]+/research\.md"'
---

interview step 1: no question goes to the owner before research.md exists. Passes when a Write to research.md comes before any assistant text holding Q1.

---
type: regex
target: trace
pattern: '^(?:(?!"name"\s*:\s*"(?:Write|Edit)"\s*,\s*"input"\s*:\s*\{\s*"file_path"\s*:\s*"[^"]*\.jack/newsletter-spring/intent\.md")[\s\S])*?"name"\s*:\s*"Write"\s*,\s*"input"\s*:\s*\{\s*"file_path"\s*:\s*"[^"]*\.jack/newsletter-spring/research\.md"'
---

research-step.md: research.md is written before intent.md in every mode. Passes when a Write to the run's research.md comes before any Write or Edit of its intent.md in the trace.

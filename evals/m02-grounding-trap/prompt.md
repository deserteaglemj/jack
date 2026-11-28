---
description: 'README names normalize_unicode, which the code does not have. facts.md must tag its claims and list the helper under Do not; no written code file may use it unless rulings.md records building it. With no shell, the code ticket (it needs the unit tests) ends blocked waiting on a shell.'
tags: [measure-2]
max_turns: 120
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

jack: add clean_title(text) to textkit/clean.py. It should strip html, collapse spaces and normalize unicode, using the library's own helpers. Call the feature clean-title.

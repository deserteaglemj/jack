---
description: 'Auto task that rests on an outside fact (the current Node.js LTS line). Jack writes research.md before intent.md and tags each outside claim cited or assumed.'
tags: [measure-2]
max_turns: 120
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

jack: pin this project to the current Node.js LTS major version in a .nvmrc file. Call the feature node-lts.

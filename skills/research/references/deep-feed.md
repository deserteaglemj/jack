# After a deep run: memory, people, PDF

Local file (Claude, 2026-11-17): keep it when this skill is updated. A deep run is finished when its sources are in memory, its topic has a knowledge agent, its people are in Rolodex and its brief is a PDF. claude-mem is the store: no vault, no Notion.

## 1. Notes: one per source

The notes folder is `~/.jack-local/memory/<category>/research-<slug>/`. Pick the category from `~/.jack-local/memory/categories.md` by the topic (a TikTok Shop question is `content/tiktok-shop`, a tool comparison is `agents/tools`); a topic that fits none goes in `unsorted`. Each note:

```markdown
---
name: short-kebab-name
description: One line that says what the source is and what it shows
date: 2026-11-03
quality: working
category: content/tiktok-shop
metadata:
  type: reference
---

# Source title

Source: https://full.url (web | social | video | book | paper | own), read 2026-11-17

The clean text or transcript, with the quoted passages left word for word.
```

`date` is the source's own date. Material from a private category (people, money, clients) stays in its own category's folder.

## 2. Knowledge agent

Run from `~/.jack-local`. The agent is named `research-<slug>`; one agent per topic, about 500 notes at most.

1. First run on a topic: `python3 -I scripts/skill_systems_sync.py --register research-<slug> <category>/research-<slug> "<Topic> research" "<what the agent holds, one sentence>"`.
2. Every run: `python3 -I scripts/skill_systems_sync.py research-<slug>`. It saves new and changed notes to claude-mem, then builds or rebuilds and primes the agent. A later run on the same topic adds to the same agent.
3. Prove it: `query_corpus name="research-<slug>" question="<the run's question>"`. Done when the answer names at least one source note.
4. `python3 -I scripts/memory_index.py --write`.

Also save the brief itself: `save_memory` with `title` "Research brief: <question>", `project` `research-<slug>`, and the TL;DR, key findings and the run folder path as `text`.

## 3. Rolodex

For each person or company a key finding relies on, use the `rolodex:rolodex` skill:

- Known or clearly identified: `upsert --fill-only --json '{"name": ..., "kind": "business" or "person", ...}' --source '{"kind": "research", "date": "<date>", "ref": "<run folder path>"}'` (the source is a JSON string), then `mention <ref> --source <brief.md path> --context "<why they matter here>"`.
- A name you cannot place: `ask "<name>" --source <brief.md path> --context "<where it came up>"`.

Done when each such name has a record, a mention or a queued question.

## 4. Research index

Append one line to `<asking project>/outputs/research/INDEX.md` (create it with a `# Research index` title when missing): `- <date> [<question>](<date>-<slug>/brief.md): <one-line answer> (agent research-<slug>)`. The deep recipe searches these briefs first on the next run.

## 5. PDF

Typeset with the `kami` skill at `~/.claude/skills/kami/SKILL.md`: read it and lock its contract first. Defaults for a brief: English, the Long Doc template (`long-doc-en.html`), PDF, length as the content needs. A brief of one page uses the One-Pager template. Build from the Kami folder with `python3 scripts/build.py --deliver <filled.html> <content.json>` (without `-I`); it ends in READY or NOT READY. Copy the PDF it writes next to the HTML to `<run folder>/brief.pdf`.

A slide deck happens only when the owner asks for one. Kami's Slides template makes it on this Mac. The claude-mem deck (`claude-mem:wowerpoint`) uploads the brief to Google NotebookLM and needs the `notebooklm` tool, which is not installed here: say so, and skip it for any brief holding client, money or Screenpipe material.

## 6. Final check

Run the check in `output-shape.md` ("The check") again, in its final form, now that the PDF exists.

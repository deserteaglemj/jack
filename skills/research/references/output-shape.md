# Output shape

Local file (Claude, 2026-11-17): keep it when this skill is updated. Every research answer leaves in one of these two shapes, and a script checks it before the run is called done. The shapes also live in `~/.jack-local/scripts/research_check.py`: change both together.

The template is a maximum: leave out an optional section that would be empty, add none.

## Light brief (in chat)

```markdown
## Answer
Two to four sentences that answer the question asked.

## Key findings
- One finding per line, with the number of each source behind it. [1][2]

## Sources
1. Title, https://full.url, 2026-11-03
2. Title, https://full.url, undated

## Not checked
- What the run did not look at, and what would settle it.
```

Check it before sending: `python3 -I ~/.jack-local/scripts/research_check.py --light -` with the brief on stdin. Done when it prints `ok light brief`.

## Deep run folder

`<asking project>/outputs/research/<YYYY-MM-DD>-<slug>/` holds `brief.md`, `sources.jsonl` and `brief.pdf`. With no asking project, use `~/.jack-local/outputs/research/`.

`brief.md`:

```markdown
---
question: The question in one sentence
decision: The decision this informs
mode: deep
date: 2026-11-17
confidence: medium
sources: web 6, social 4, video 2, book 1
notes: ~/.jack-local/memory/<category>/research-<slug>
---
# Title

## TL;DR
## Key findings
- One claim per line, its source numbers, then its level. [3][7] (high)
## Contradictions
## Gaps
## Next steps
## Sources
## Rerun inputs
```

- Required: TL;DR, Key findings, Gaps, Sources, Rerun inputs. Optional: Contradictions (both sides, each with its source numbers), Next steps.
- Gaps names every source type that came back empty or was skipped, and why.
- Rerun inputs lists the exact queries, handles, URLs and date window, so the watch recipe can run the same search later.
- `sources:` in the header counts `sources.jsonl` by type.

`sources.jsonl`, one line per source:

```json
{"id": 3, "type": "web", "title": "Page title", "url": "https://full.url", "date": "2026-11-03", "confidence": "medium", "quote": "words copied from the source", "note": "page-title.md"}
```

- `type` is one of `web`, `social`, `video`, `book`, `paper`, `own` (what the owner already had: claude-mem, Rolodex, Screenpipe, a past brief).
- `note` is the file name of that source's note inside the `notes:` folder. `quote` must appear in that note word for word: this is what ties a claim to something saved.
- `date` is the source's own date, or `undated`.

## Confidence is counted

| Level | Rule |
|---|---|
| high | Two or more independent sources (different sites) say it |
| medium | One strong source: a primary document, official docs, first-hand data |
| low | One weak source: a single post, a comment, a summary of someone else's claim |

Overall confidence in the header is the level of the weakest finding the TL;DR depends on.

## The check

`python3 -I ~/.jack-local/scripts/research_check.py <run folder>` after the brief is written, and again with `--final` after the PDF is rendered. Done when it prints `ok deep brief`. Each problem line names the finding or source to fix; fix the brief or drop the claim, never loosen the claim's level to pass.

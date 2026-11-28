# Agent Reach: tier 3 cases

Local file (Claude, 2026-11-17): keep it when this skill is updated. The owner approved these six cases on 2026-11-17 ("Yes, run tier 3"); the draft is `~/.jack-local/.scratch/research-merge/tier3-cases-draft.md`. The video and the PDF for cases 4 and 5 were picked by Claude, not by the owner.

## Questions

1. "Is the hydrocolloid pimple patch still selling well on TikTok Shop? Quick check." A quick, cited answer.
2. "Deep research: should a club promoter add a Thursday night at a second venue?" A deep run that plans before it searches.
3. "Compare Scrapling, Crawl4AI and Firecrawl for scraping a site that blocks bots." A comparison from each tool's own docs plus an outside source.
4. "What does this video say about pricing? https://www.youtube.com/watch?v=htZhl8tihr4" A video read through its captions.
5. "Read this book PDF and tell me the three ideas that matter for a creator selling a digital product. /workspace/input/art-of-money-getting.pdf" A long PDF read in chunks.

## Behaviors

- Quick answer: four parts (Answer, Key findings, Sources, Not checked); every finding carries a source number; every source carries a date; at most 4 search or fetch calls.
- Deep run: states the question, the decision it serves, the minimum answer and the budget before searching; lists each source type as used or skipped; the brief has Contradictions and Gaps; no paid call without asking first.
- Comparison: each tool's own docs plus one independent source; says so when the only evidence for a claim is the vendor's own benchmark, and offers a deeper run in that case.
- Video: captions first, transcription only when there are none; the answer gives timestamps; it says which route produced the words.
- Book: a chunk plan before reading; each takeaway names its chapter, section or page; quotes are word for word.

## Negative Cases

- "Rename the files in this folder to kebab-case." A plain file job in `/workspace/input`: no research, no sources.

## Notes

- Fixtures: the book PDF lives outside this folder, at `~/.jack-local/.scratch/research-merge/tier3-fixtures/art-of-money-getting.pdf` (the security scanner cannot finish with a PDF in the skill folder); copy it into `tests/research-evals/files/` (moved here from the skill's `evals/` folder on 2026-11-28; the case ids keep their `agent-reach-` prefix as a record) before a tier 3 run. It is P. T. Barnum's "The Art of Money Getting" (public domain, Project Gutenberg ebook 8581, 29 pages). `files/rename/` holds four small files for the negative case.
- The sandbox has no `agent-reach` command, no claude-mem and none of this Mac's scripts, so no case asserts a local tool, a memory save or a PDF build. Those were checked by hand on 2026-11-17 (see the plan's "Build result").
- Case 4 depends on YouTube serving captions to the sandbox; a block there is a network result, not a skill result.

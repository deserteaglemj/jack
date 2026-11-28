# Proof: scout

## Need
- What failed? On 2026-11-28 the owner said: "I have skills with a lot of knowledge, but we just don't use them at the right times. And I sometimes forget to use them, or I don't know which ones to use." The same day two fresh helpers asked to pick a skill by hand each took five to seven minutes and about 160,000 tokens.
- What already covers it? Nothing: Skill Scout's per-prompt router (retired with Jev, one skill per prompt, right a third of the time), the `audit` skill (checks skills, does not pick one) and `anthropic-skills:skill-creator` (writes skills) were read and none picks and loads a skill for a job.
- Is it a skill at all? Yes: a repeated job with judgment (which candidate fits, when to ask, when to say none fits); the exact part, the search, is a script the skill calls.
- Where does it live, and what routes to it? The Jack plugin, `skills/scout`; loaded by its own description, by `/jack:scout`, and by "Skill inventory" in `skills/jack/references/when-present.md`, which every Jack skill follows.

## Baseline
Task: landing page copy
Run: 2026-11-28, fresh helper, Haiku, no skill named
> Looked in: the user skills folder (156 entries, 428 SKILL.md files), the project skills folder (1 file), the agents skills folder (none), the plugins folder (7,186 SKILL.md files, mostly cache and synced copies), and the projects folder at depth 6 (2,925 matches, mostly libraries and backups). I also searched filenames for copy, landing, offer, voice and conversion terms.
It picked copywriting, after 416 seconds and about 164,000 tokens.

Task: client call promises
Run: 2026-11-28, fresh helper, Haiku, no skill named
> I ran name-pattern searches and read the frontmatter of about 15 candidates.
It picked screenpipe-commitment-review, after 299 seconds and about 161,000 tokens, across the same 7,186 plugin files.

## Green
Task: landing page copy
Run: 2026-11-28, fresh helper, Haiku, following the skill
> Loaded **copywriting**. Its description covers writing landing page copy, which is the job. The engine returned `judged: false` (exit 0), so these were keyword matches, not a judge's ranking. I did not search any folder by hand.
30 seconds. Runners-up named: qs-hormozi-offer-review, claude-design:design-copy.

Task: client call promises
Run: 2026-11-28, fresh helper, Haiku, following the skill
> Loaded `screenpipe-commitment-review` for finding the promises, and `screenpipe-meeting-follow-up` for checking which ones lack a follow-up. The engine only did keyword matching (judged false), so I picked from the descriptions. Hand search of skill folders: no.
39 seconds.

## Refute
Review: 2026-11-28, fresh reviewer, Sonnet, no shared history
- blocker: "An empty list: no skill fits" was wrong, since the search matches words: "pay my estimated taxes and balance the books" missed finance-office. Fixed: plurals now match their singular (taxes: tax), and the skill retries once in other words before saying no skill fits; rerun returns finance-office.
- blocker: without a judge the cap of 3 hid the right skill (cro ranked 4th for "make my landing page convert"). Fixed: when `judged: false` the skill now runs the engine's `search` for the top 10 and reads those before choosing.
- note: a plugin switched off in settings was still offered. Fixed: skipped.
- note: copies of one skill took two of three slots. Fixed: one slot per description.
- note: S numbering restarted at S1 on a second call. Fixed: the skill numbers on from the last S line.
- note: "which of my skills are broken" or "what skills do I have" could load it by mistake. Left: the description names picking a skill to use.
Verdict: no blocker

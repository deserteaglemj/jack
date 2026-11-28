# Attribution

Source: five skill-authoring skills, one row each in the table below
Commit: one per source, in the table's second column
Licence: MIT (three sources), Apache 2.0, CC BY 4.0 and the author's own work; all pass the licence gate
Adapted: 2026-11-28

Skilly was written fresh on 2026-11-28 from notes on five skill-authoring skills, plus a sixth source that one of them credits. No file was copied from any of them. Ideas, procedures and a few short rules were taken, as listed here. Where a rule is quoted word for word, it is marked.

| Source | Version read | Licence | What skilly took |
|---|---|---|---|
| SkillForge v6, github.com/tripleyak/SkillForge | commit 4fc8bb4 (2026-07-29) | MIT, "Copyright (c) 2025" | The gate order (duplicate triage, baseline before writing, spec, writing in a fresh context, REFUTE review). The REFUTE charge in `test.md`, quoted. The doctor's checks: description collisions, duplicate names, stale paths, dated model ids. The idea that a should-load query must share a word with the description |
| harness-authoring, the author's own skill | private repo, commit 55c1286, read 2026-11-28 | Own work, Copyright Marquis Jackson | The four-question need gate, quoted. The three greps and the ten red flags in `adapt.md`, quoted, with red flags 5 and 6 reworded to name folders without their home paths. The risk levels. The with-and-without trial rules. The router row and the ledger record |
| skill-creator, github.com/anthropics/skills | a local copy at commit dc737e2, read 2026-11-28 | Apache 2.0, "Copyright 2026 Anthropic, PBC" | The three loading levels and the size guidance in `craft.md`, restated. The trigger-description loop, which skilly calls where it is installed and does not copy. No file of skill-creator ships in this plugin |
| skillify 0.3.2, github.com/coreyhaines31/makerskills | folder commit 9ffc571 (2026-11-11) | MIT, "Copyright (c) 2026 Corey Haines" | The split into create, adapt, update and test. The four create inputs. The keep, adapt, add buckets and the attribution file's fields. The licence table. The change types, the three propagation passes, memory-or-skill triage and the semver rule. The dry-run scenario set and its criteria |
| writing-skills, github.com/obra/superpowers | folder commit 2ce8aa1 (2026-10-21) | MIT, "Copyright (c) 2025 Jesse Vincent" | No skill without a failing test first. Pressure scenarios with three or more pressures. The excuses table and red-flags list. Matching the form to the failure. Triggers-only descriptions and "never summarize the workflow" |
| exercise-asb-skill, asmartbear/asb-skills, by Jason Cohen | by way of skillify's test rubric | CC BY 4.0 | The dry-run method behind skillify's scenarios: quarantine, a simulated user, "no quote, no finding" |

## Where skilly differs from its sources

- The baseline is enforced by a command (`skilly_check.py gate`), not only stated.
- A missing licence file is a stop. Skillify's own table says warn in one place and red in another.
- A wording-only edit needs no new baseline. writing-skills' rule covers every edit; its testing note exempts pure reference skills.
- Skillify's test mode is a dry run over a set of scenarios with a realistic user, not an attack by named personas as the first audit described it. The scenario set is what skilly uses.
- SkillForge's scripts, installers, hooks and friction mining are not here. `skilly_check.py` re-implements a few of its checks in new code.

## Licence notices

MIT (SkillForge, makerskills, superpowers), for the quoted REFUTE charge and the adapted procedures:

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

CC BY 4.0 (asb-skills): credit as in the table above; the method was changed in adaptation.

## Upgrade path

Compare each source's newest commit with the one in the table. When one differs, read what changed and bring it in through update mode, then change the row.

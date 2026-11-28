# GitHub sweep for jack:tester

Run 2026-11-28 with the `gh` CLI, signed in. The owner asked for a real sweep of public skills about writing tests, TDD, verification and evals. Every search is listed with what it turned up; every repo looked at is listed as kept or dropped with the reason. Kept sources were downloaded into a scratch folder outside the plugin (one subfolder per repo, never run), vetted before reading (`vet.md`), and read as data.

## Searches run

Repo searches (`gh search repos "<query>" --sort stars --limit 10`):

| Query | What it turned up |
|---|---|
| `claude skill test-driven development` | One repo with 0 stars (Asher-/claude-skills-test-driven-development) |
| `agent skills testing` | Mostly unrelated or spam-like repos (a Roblox UI, an audio app, a game translator); a few tiny skill test harnesses (skill-unit, skill-lab, skillseal) |
| `claude code skills tdd` | One repo with 0 stars |
| `skills verification evals claude` | Nothing |
| `SKILL.md testing` | Two repos with 0 stars (skill-ci, site-prompt) |
| `topic:claude-skills tdd` | Shelpuk-AI-Technology-Consulting/agent-skill-tdd (32 stars) and lists or bundles (awesome-claude-skills, claude-night-market, rune) |
| `topic:agent-skills testing` | Large unrelated skill repos (code review, drawio, logo design) |
| `topic:claude-code-skills` | Lists and bundles (claude-code-best-practice, agentic-awesome-skills, awesome-agent-skills) |
| `claude skills tdd testing in:readme` | mattpocock/skills, obra/superpowers, affaan-m/ECC, plus awesome lists |

Code searches (`gh search code "<query>" --filename SKILL.md --limit 20`):

| Query | What it turned up |
|---|---|
| `test-driven development` | About 20 tdd skills: codeaholicguy/ai-devkit, rshankras/claude-code-apple-skills, Mindrally/skills, softspark/ai-toolkit, g2i-ai/agents and others, most of them small |
| `writing tests` | testdino-hq/playwright-skill, takahirom/roborazzi, liza-mas/liza, menkesu/awesome-pm-skills (eval-plan) and others |
| `verification before completion` | About 20 copies or forks of superpowers' verification-before-completion (Vibe-Skills, openakita, pedronauck/skills, PramodDutta/qaskills and others) |
| `evals` | swyxio/skills (make-evals), tripleyak/SkillForge, Sathvikar01/Agent-engineering-skills (tool-evals) and others |
| `property-based testing` | Language bundles (rmyndharis/antigravity-skills, Mindrally/skills), nWave-ai/nWave |
| `mutation testing` | thedaviddias/Front-End-Checklist (mutation-testing), mbj/mutant, vibeeval/vibecosystem, PramodDutta/qaskills |
| `test quality` | Code-review skills, marckohlbrugge/37signals-skills (rails-testing), pproenca/dot-skills (tdd) |
| `property` with `--owner trailofbits` | trailofbits/skills plugins/property-based-testing |

Repo facts (`gh api repos/<owner>/<repo>`: stars, licence, last push) and pinned commits (`gh api repos/<owner>/<repo>/commits/HEAD`), files listed with `gh api repos/<owner>/<repo>/git/trees/<commit>?recursive=1` and fetched one by one with `gh api -H "Accept: application/vnd.github.raw" repos/<owner>/<repo>/contents/<path>?ref=<commit>`.

## Repos looked at

| Repo (stars, licence by the API) | Commit | Verdict | Why |
|---|---|---|---|
| obra/superpowers (328848, MIT) | 22f0b46 | Kept, adapted | test-driven-development (with writing-good-tests.md) and verification-before-completion: name the break, independent expected values, the mutation check, red for the right reason, the verification table. Vet pass |
| mattpocock/skills (334611, MIT) | bbadaa6 | Kept, adapted | skills/engineering/tdd with tests.md and mocking.md: seams, tautological tests, mocks only at system boundaries. Its SKILL.md is identical to the tdd skill installed on the owner's Mac. Vet pass |
| anthropics/skills (201796, no licence at the top) | e4bb5d9 | Read for ideas only | skills/claude-api/shared/evals: grade the end state, a wrong-but-plausible answer must fail, known negatives, the mechanism-is-wired check, never trust a zero. The skill folder's LICENSE.txt is Apache-2.0, but `check vet` classed it stop (its appendix line "you may not use this file" matches the restricted pattern), and a stop is the owner's to lift, so no text was adapted |
| swyxio/skills (203, MIT) | 5d7deeb | Kept, adapted | make-evals: harness tests are not model evals, report unrun as unrun, never present a skipped or errored run as a pass, keep failing cases. Vet pass |
| thedaviddias/Front-End-Checklist (74845, MIT) | e8d14d0 | Kept, one idea | mutation-testing: coverage says what ran, a killed mutant says what is caught. Its setup steps install packages and were dropped. Vet pass |
| Shelpuk-AI-Technology-Consulting/agent-skill-tdd (32, MIT) | af17db9 | Read, nothing taken | An always-on workflow tied to three outside tools (Serena, a web search server, a review server); its testing advice is covered better by superpowers. Vet pass |
| trailofbits/skills (8476, CC-BY-SA-4.0) | 149d7b2 | Read for ideas only | property-based-testing: the property catalog, the two ways a property test asserts nothing (tautology, vacuity). Share-alike is not on the ticket's adapt list; `check vet` also classed its licence stop |
| mbj/mutant (2214, a commercial EULA) | 233c802 | Read for ideas only | SKILL.md: a new test must fail against the mutated code, and an equivalent mutant is named, not chased. Licence stop |
| codeaholicguy/ai-devkit (1674, Apache-2.0) | f8860ed | Read for ideas only | skills/tdd: red must fail for the right reason, not an import error. Its last step runs `npx ai-devkit@latest` (red flag 1, a fetch at run time), dropped. `check vet` classed the licence stop, as for anthropics/skills |
| testdino-hq/playwright-skill (426, MIT) | not fetched | Dropped | Browser-test specific; Jack's checks are not browser tests |
| nWave-ai/nWave (636, MIT) | not fetched | Dropped | Property-based testing per language; trailofbits covers the idea more directly |
| NTCoding/claude-skillz (369, no licence) | not fetched | Dropped | No licence; its verification skill was one of the superpowers copies |
| pedronauck/skills (658, MIT) | not fetched | Dropped | A curated copy of superpowers' verification-before-completion |
| PramodDutta/qaskills (252, MIT) | not fetched | Dropped | Seed copies of superpowers and mutation-testing skills already read at their source |
| marckohlbrugge/37signals-skills (730, no licence) | not fetched | Dropped | Rails-specific, no licence |
| softspark/ai-toolkit (180, Apache-2.0) | not fetched | Dropped | A tdd skill among 94; nothing beyond superpowers in its search hit |
| rshankras/claude-code-apple-skills (912, MIT) | not fetched | Dropped | Swift and XCTest specific |
| tripleyak/SkillForge (search hit for `evals`) | not fetched | Dropped | A skill-authoring skill, already a source of jack:skilly, which tester points to for testing a whole skill |
| affaan-m/ECC (312256, MIT) | not fetched | Dropped | A general agent setup bundle; the search hit was its README, not a testing skill |
| Search-only hits (Asher-, skill-unit, skill-lab, skillseal, skill-ci, site-prompt, awesome lists) | not fetched | Dropped | 0 to 1 stars, empty, or lists of links with no skill text of their own |

The local source, the tdd skill under the owner's ask-matt router (present when that folder exists), was read too; it matches mattpocock/skills at the commit above.

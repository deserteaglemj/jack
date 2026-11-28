# Attribution

Source: four MIT skills on GitHub, one row each in the first table below, plus Jack's own rules
Repository: https://github.com/obra/superpowers, https://github.com/mattpocock/skills, https://github.com/swyxio/skills, https://github.com/thedaviddias/Front-End-Checklist
Author: Jesse Vincent; Matt Pocock; Shawn Wang (swyx); David Dias
Commit: one per source, in the table's second column
Licence: MIT (four sources), pass; the sources read for ideas only are listed in the second table
Adapted: 2026-11-28

Tester was written fresh on 2026-11-28. No file was copied from any source and no sentence was pasted: ideas and rules were rewritten in Jack's plain words, and examples were replaced with Jack's own (the Stop guard, licence_text_class, the interview rule). The sweep that found these sources is `evals/sweep.md`; the vetting is `evals/vet.md`.

## Adapted

| Source | Version read | Licence | What tester took |
|---|---|---|---|
| obra/superpowers, skills/test-driven-development (SKILL.md, writing-good-tests.md) and skills/verification-before-completion | commit 22f0b46 | MIT, "Copyright (c) 2025 Jesse Vincent" | Naming the break before writing the test, and the change-detector warning (step 2). Literal, independent expected values (step 5). Red for the right reason, not an error (step 6). The mutation check list (`code.md`). Copy the whole real shape when mocking. A green test beside a red suite is not green, and fresh evidence before any claim (step 8) |
| mattpocock/skills, skills/engineering/tdd (SKILL.md, tests.md, mocking.md) | commit bbadaa6 | MIT, "Copyright (c) 2026 Matt Pocock" | Testing at the public interface, the test that survives a rewrite, and verifying through the interface instead of a side channel (step 3, `code.md`). Tautological tests (step 5). Mocks only at system boundaries (`code.md`) |
| swyxio/skills, make-evals | commit 5d7deeb | MIT, "Copyright (c) 2026 Shawn Wang (swyx)" | A harness test is not a model eval, so a text check says it does not prove behaviour (step 9, `text.md`). Unrun is reported as unrun, never as a pass (`not-code.md`). Never weaken a check to make it pass (Rules) |
| thedaviddias/Front-End-Checklist, skills/mutation-testing | commit e8d14d0 | MIT, "Copyright (c) 2017-2026 David Dias" | Coverage says what ran; a caught mutation says what is protected (`code.md`, the mutation check) |

## Read for ideas only (no text adapted)

| Source | Version read | Licence | The idea |
|---|---|---|---|
| anthropics/skills, skills/claude-api/shared/evals (eval-audit.md, build-eval.md), https://github.com/anthropics/skills | commit e4bb5d9 | Apache-2.0 in the skill folder, classed stop by `check vet` (see `evals/vet.md`) | A deliberately wrong but plausible answer must fail (step 7). Grade the end state, not the transcript (step 3, `not-code.md`). Known negatives for a judge (`not-code.md`, the planted fault) |
| codeaholicguy/ai-devkit, skills/tdd, https://github.com/codeaholicguy/ai-devkit | commit f8860ed | Apache-2.0, classed stop by `check vet` | A red step that fails on an import error is not red (step 6) |
| trailofbits/skills, plugins/property-based-testing, https://github.com/trailofbits/skills | commit 149d7b2 | CC BY-SA 4.0 | A test can assert nothing by tautology or by filtering out every input; prefer the strongest property the code has |
| mbj/mutant, SKILL.md, https://github.com/mbj/mutant | commit 233c802 | A commercial licence agreement | A new test must fail against the mutated code; an equivalent mutation is named, not chased (`code.md`) |

## Jack's own rules gathered here (the owner's work, Copyright Marquis Jackson)

- skills/build, "The laws": no production code without a failing test; the `Red:` line; values from an independent source; the not-code order.
- skills/tickets, "Pass criteria": `Tested at:` for code, `Proved by:` for the rest, an `[assumed]` fact first.
- skills/check, steps 1 and 5: fresh proof, and the `git stash` red check for a test written late.
- skills/hooker, steps 3 to 5 and `references/failure-policy.md`: the spec card's three case kinds, the runner's outcomes, red against `true`, a missing script is not red.
- skills/skilly, `references/test.md`: testing a whole skill with helpers stays there.
- `.jack/pitfalls.md` (in the project's run folder, present when it exists): P3 (an assumed format checked on a real file), P8 (build tests from the source's own table), P10 (a fixture shaped unlike the real thing), P11 (a checker's text promising more than it reads), and the P2 note on reading a check to its return.

## Where tester differs from its sources

- superpowers says a skill or script is never tested by grepping its text. Jack keeps free text checks because a live model run is a paid run that needs the owner's yes; tester makes each one say it proves the text, not the behaviour, and pairs it with loophole copies that must fail.
- superpowers and ai-devkit tell the agent to delete code written before its test. Jack's check skill instead proves a late test red with `git stash`; tester follows Jack.
- mattpocock's tdd asks the user to confirm seams before any test. Inside a Jack run nothing is asked: the ticket's `Tested at:` line is the agreed seam.

## Licence text

MIT (superpowers, mattpocock/skills, swyxio/skills, Front-End-Checklist), with each copyright line as given in the table above:

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Upgrade path

Compare each source's newest commit with the one in the tables. When one differs, read what changed and bring it in through jack:skilly's update mode, then change the row.

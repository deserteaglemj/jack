# The sixteen skills

| Skill | Job |
|---|---|
| `jack` | Entry. Picks the path (auto, interview, size gate), resumes a run, shows status. The only skill the agent can start on its own. |
| `auto` | The unattended run: zero questions, open decisions become recorded rulings, real stops become blocked tickets. |
| `interview` | Research first, then rounds of numbered questions, each with a pick that a fresh helper has argued against, a builder check, and one short approval card: the only approval of the run. Huge or foggy work takes the map path: decision tickets settled one at a time. |
| `ground` | Reads the real sources and writes `facts.md`: tagged claims, a code map, a Do not list. |
| `tickets` | Thin tracer-bullet tickets, one file each, with blockers, status, the skills to load and checkable pass criteria. |
| `build` | Builds the frontier test first, one worktree per helper, merged behind a build-and-test gate; a stuck ticket halts as blocked. |
| `check` | Fresh proof per ticket, bad-pattern scan, a review per ticket and a two-part whole-change review, then converge. |
| `look-back` | Pitfalls the next run reads, proposed fixes, `summary.md`, memory save, and filing decisions, terms and follow-ups to their homes. |
| `debug` | Finds the root cause of a failing check, writes a test on the faulty function, then fixes it. Works alone or inside a run. |
| `research` | The research skill, made from agent-reach: routes a lookup, a link, a video or a deep report to one recipe and returns a cited answer. Every run loads it before the intent and searches the web each time, light and free. The same research step asks `jack:scout` for the skills each need of the plan calls for, and the tickets stage asks it again for every ticket. Starts on its own for any research request. |
| `hooker` | The hook skill: makes, changes or judges a Claude Code hook in seven steps, each ending on a check: earn it with a base rate, read the current spec, write a spec card of cases, pick the failure policy, test before wiring, wire and validate, prove it live and recount. Typed by hand (`/jack:hooker`) or named on a ticket. |
| `skilly` | The skill-authoring skill: creates a skill, adapts an outside one, updates one, tests one, or runs a checkup across skills. Hard gates: a real need, no duplicate, a failing baseline before any skill text, security and licence vetting, and a proof file that `scripts/skilly_check.py gate` accepts. Typed by hand (`/jack:skilly`) or reached from a router. |
| `scout` | The skill picker: scans every skill on the machine (yours, the project's, every installed plugin's), ranks them for the job in the conversation, and loads the best one. A paid Claude API judge ranks candidates when a key is present. Every Jack skill calls it, and one light per-prompt hook names the three closest skills. Starts by itself when you ask which skill to use. |
| `tester` | The test-building skill: one method for a test or check that can actually fail, for code, hooks, skill text and work that is not code. The tickets, build and check stages load it before they write a check. Typed only. |
| `offer` | The offer skill: builds, audits or fixes an offer (core deliverable, bonuses, guarantee, urgency, name, price and payment) behind evidence gates, with `marketing-psychology` as a reference pointer, FTC legal notes, and evals. Every new commitment stays a proposal until the owner approves it. Typed by hand (`/jack:offer`) or reached from a router. |
| `domain` | Finds the best domain names, then shows each one across every ending (.com, .co, .net, .io, .ai, .app and more) with first-year and renewal prices, aftermarket links, a USPTO and handle screen on the finalists, and a ranked pick. Loads by itself on a domain request or typed as `/jack:domain`; never buys without the user's "buy it". Adapted from coreyhaines31/makerskills (MIT). |

The eight stage skills are typed by hand (`/jack:check`) or reached through `jack`. Each one also works alone, for example `/jack:check` on work Jack did not plan.

---
name: interview
description: "Jack stage 1: researches first, then interviews the owner in rounds of numbered questions, each with a recommended pick that has survived a challenge, until every decision is settled (as a map of decision tickets when the work is huge or foggy), then writes intent.md, runs the builder check and asks him once, on a short approval card, for the one approval of the run (or shows the card for reading and goes on, when his yes to the last round leaves nothing open). Type /jack:interview <idea>, or reach it through jack when he asks to be interviewed or grilled."
disable-model-invocation: true
---

# Interview

Goal: the right thing gets built. Nothing is planned until the owner has approved a written intent, and he approves once: the question rounds, then one approval card (step 7), or his yes to the last round when it leaves nothing open.

Shared files are in `${CLAUDE_PLUGIN_ROOT}/skills/jack/references/` (if that name shows unexpanded, it is the folder two levels above this file). Read `run-folder.md`, `rulings-and-stops.md`, `research-step.md` and `templates.md` before step 1.

**Used alone** (typed as `/jack:interview`, no run): run "First run in a project" (`run-folder.md`) if `.jack/homes.md` is missing, make the run folder by "New run" with `Mode: interview`, run the steps, then go on by "Next stage" in `run-folder.md`. Typing this skill starts a whole run, not one stage: the approved intent is built, checked and looked back on. Load `jack:scout` first, with the request as the need ("Skill inventory" in `when-present.md`).

## The design tree

Every decision the work needs is a node in a **design tree**: settling one decision opens the decisions that hang off it. The **frontier** is every decision whose prerequisites are already settled, the questions you can ask now without guessing at answers you have not heard.

- **Facts are your job.** Before a question goes to the owner, check files, git, docs, tools and earlier runs (`.jack/*/intent.md`, `rulings.md`, `.jack/pitfalls.md`, and memory search when claude-mem is present). A question a file can answer never reaches him: put the fact in the next question instead.
- A fact that takes real digging goes to a fresh subagent. Do not wait on it: only the questions downstream of it wait; ask the rest of the frontier now.
- **Helpers fail by a fixed rule.** A fact helper, the builder check or the pick challenger that errors, times out, returns nothing or leaves out a required part follows "A failed helper" in `when-present.md`: one retry, then you do its job yourself, with its ruling.
- **Decisions are his.** Put each to him and wait.
- **Hold the bar.** An answer with no choice, fact, number, name or date in it ("should be fine", "whatever works", "we'll figure it out") is not an answer; "yes" to a pick is. Stay on that question: say plainly that it is not settled yet and offer one or two sharper candidate answers. After two pushes, record his words verbatim, tagged `(unanswered)`, under Discretionary in the `intent.md` draft, take your pick as a ruling (`R<n>`), and move on (a real stop is never ruled on: it goes under Stops for the owner). A candidate you offered is his only when he states or adopts it.
- **Answers are saved.** Start `intent.md` from the template when the first round is sent, with no `Approved:` line. Write each answer under Locked, in his words, as it arrives, so a session that dies resumes without asking twice. Step 5 completes this file.

## Steps

1. **Research.** Follow `research-step.md` and write `research.md`. No question goes to the owner before this file exists. On the Map path (the jack skill's path table), run the Map section below next; it takes the place of steps 2 to 4.
   Done when `research-step.md`'s last "Done when" holds.

2. **Read.** Read the principles, then what the request touches. List the design tree's first frontier. **Worth building:** when neither the request nor `research.md` settles it, the first question of round 1 is whether to build this now, showing what Prior art says already exists and what the work would displace, with your pick. On "no", set `Next: none: not built, <his reason>`, `Stage: finished` and `Run: finished` in `state.md`, set the run's index line to `finished: 0 done, 0 blocked` with "(not built)" after it, and send the Final report with "Not built" and his reason as its first line. A request that is only a go/no-go between options, with nothing to build yet, is a decision and not an interview: say so, and when the decide skill is present point him to `/decide`.
   Done when each frontier question names the `F<n>` or `A<n>` lines of `research.md` and the facts it rests on.

3. **Ask a round.** Draft the round, then run "Pick challenge" in `rulings-and-stops.md` on every recommended answer in it, and change each pick whose challenge you cannot answer from `research.md`. Only then send the round: the whole frontier in one message, at most five questions, in this layout:

   ```
   **Next action for you:** answer the questions below. "Yes" takes my pick, or reply by number.

   ❓ **Q1** - **<the decision, as a question that "yes" accepts>**: <one or two plain sentences on what this is> (rests on: research.md F<n>, A<n>)
   - <option or fact>: <what it changes>
   - <option or fact>: <what it changes>

   ➡️ Yes, <the recommended answer in a few words>, because <the reason from research.md, citing F<n>>.

   ---

   **Next:** reply "yes" or answer by number.
   ```

   One decision per question. Each question names the `research.md` lines it rests on. Every recommended answer, without exception, carries the word "because" and its reason from them; before sending, re-read each ➡️ line and add the reason to any that lacks one. A question that depends on another question still open in this round waits for a later round. Write the round as chat text, never a pop-up. Then wait for his answers.
   Done when every pick in the round has its `C<n>` entry in `rulings.md`, the round is sent with those picks, every question has its `rests on:` line and a reason with an `F<n>` citation, and you have his reply.

4. **Recompute.** Fold his answers in: each settled decision pushes the frontier outward. A new unknown his answers raise goes through steps 1 to 3 of `research-step.md` and gets its own `F<n>` line before a question rests on it; a new need gets one `jack:scout` call (its step 4). If a question needs a running answer (does this state model hold, what should this look like), build a **prototype**: throwaway code next to where the real thing will live, named so anyone can see it is a prototype, started by one command, holding its state in memory, showing the full state after each action, with no polish and no tests. Record its verdict as a decision, then move the prototype to the Trash or to a throwaway branch; it never lands on the integration branch. Repeat steps 3 and 4.
   Done when the frontier is empty: every branch of the tree visited, nothing left silently assumed.

5. **Write the intent.** Complete the `intent.md` draft from the template. **Locked** holds his answers, in his words where he gave them, plus what the request and project files state. **Discretionary** names what he left to you. **Given up** names the best alternative not chosen and the downside accepted, taken from `research.md` and the `C<n>` challenges, never from a new question. **Not now** holds what is deferred on purpose. **Stops for the owner** lists any real stop the work needs.
   Done when every heading is filled (or says none) and each Locked line has its source.

6. **Builder check.** Start one fresh subagent with no forked history. Give it only `intent.md`, the principles' paths, and this brief: "You will build this. List only the questions whose answer would change what you build. Do not suggest improvements." Sort each returned question:
   - already answered: point to the line, no action;
   - minor: decide it yourself, write `R<n>` in `rulings.md`, and add `R<n>: <choice>` under Discretionary;
   - his to decide: it goes on the approval card of step 7 under **Decide now**, with your recommended pick and its reason. Run "Pick challenge" in `rulings-and-stops.md` on those picks first (`C<n>` entries, as for a round). Never send it as a round of its own. A question with no sensible pick (a fact only he has) goes on the card marked "needs your answer".
   Done when every returned question is answered, ruled, or queued for the card with its challenged pick.

7. **The one approval.** This is the only approval of the run: it covers the intent and the ticket list that follows, and after it he is asked nothing (when nothing is open, his yes to the last round already gave it: "Straight on" below). Send the **approval card**, never `intent.md` itself: do not paste the intent, the plan, the research or a list of files to change. He reads the card in under a minute and decides. Layout:

   ```
   **Next action for you:** reply "yes" to start the work. This is the only approval; after it I ask nothing and park anything that needs you.

   **You get:** <the Goal, one or two plain sentences>
   **Done when:** <up to 3 Done means checks he can see himself, in plain words>
   **Decide now:** <numbered, only decisions still his, each "<question>? ➡️ <pick>, because <reason>"; or "nothing open">
   **I chose for you:** <up to 3 lines: the Given up line first when the intent has one, then rulings that are costly to undo; or none>
   **Will wait on you later:** <each Stops for the owner line; or nothing>
   **Left out:** <up to 3 Not now items; or nothing>
   Full detail: <path of intent.md>

   **Next:** reply "yes", or say what to change.
   ```

   - **12 lines at most** between the two bold action lines. **Decide now**, **Will wait on you later** and the Given up line never drop, and are the only parts allowed to push the card past 12. When the parts need more: **Left out** drops first, then **I chose for you** shrinks to its Given up line (which never drops when the intent has one), then **Done when** shrinks to one line.
   - **One "yes" takes everything**: it approves the intent and takes every pick under Decide now. A reply by number changes that pick only, is final, and still approves the rest; write it under Locked in his words. A "needs your answer" line changes the closing **Next:** line to `reply "yes" with your answer to <n>`, and the card is not approved until that answer arrives.
   - **Write the card as chat text**, never a pop-up. Change the intent and send the card again until he approves.
   - **Straight on when nothing is open.** When his "yes" to the last question round leaves nothing under Decide now, no "needs your answer" line and no line under Stops for the owner in `intent.md`, that yes is the approval: show the card for reading only, add `Approved: <date> by the owner (last round)`, and start ground in the same turn; a yes that carries a change, an open decision, a "needs your answer" line or a stop for the owner still waits on the card. The reading card is the layout above with its first line replaced by `**For reading:** your "yes" to the last round approved this, and work has started.` and its last line by `**Next:** nothing; I am on ground now.`

   Then add the last line `Approved: <date> by the owner`, unless the straight-on rule above already added its `(last round)` line (one `Approved:` line either way), and set `Stage: ground` in `state.md`. In the same turn as his approval, follow "Next stage" in `run-folder.md`: read `${CLAUDE_PLUGIN_ROOT}/skills/ground/SKILL.md` in full and go on (or the stage after it, when `facts.md` already exists). His approval is not a place to stop, recap or ask what is next. No later stage asks him to approve anything.
   Done when the card (or the reading card) was sent in that layout within its cap and `intent.md` ends in that `Approved:` line. The next stage has been read and started. From here the intent is frozen: only he changes it.

## Map

For work whose destination is unclear, or that will not fit in about nine tickets. Decide this right after the research step and write `Path: map` or `Path: normal` with the reason in `state.md`. On the map path a round holds exactly one decision: a round of several questions is wrong here, and no question is sent until every decision ticket file from step 1 exists. The map is a design tree written to files: `map.md` and one **decision ticket** per open question, in `decisions/` (layouts in `templates.md`). The map **plans and does not build**: while any decision ticket is open, no file under `issues/` is written and nothing is built. Name every decision ticket by its title in files and messages, never by a bare number. In interview mode Hold the bar applies to every decision here, the decision ticket's Answer is the saved record, and Worth building, when not settled, is the first decision ticket. In auto mode none of these asks anything: you rule.

**Who settles:** in interview mode the owner answers each decision; in auto mode you rule on each (`R<n>`, from `research.md`), with the pick challenge (`rulings-and-stops.md`) on every one. Real stops still block, in both.

1. **Chart.** Write `map.md`: Destination (one or two lines on what the end looks like), Notes, Decisions so far (empty), and Not yet specified (questions you can see coming but cannot yet phrase sharply). For each question you can phrase sharply now, even one that waits on another, write a decision ticket with `Status: open`, its options and the `research.md` lines it rests on, then fill each ticket's Blocked by.
   Done when `map.md` has its four headings and every sharp question has a decision ticket with options and research lines.

2. **Settle one decision.** The decision frontier is every open decision ticket whose Blocked by tickets are all settled; take the lowest-numbered one. Interview mode: run the pick challenge on your recommended answer, then ask it as a one-question round in the step 3 layout and wait. Auto: rule on it, challenge the ruling, write `R<n>`. Then write the Answer and `Status: settled` in the ticket, add its line to Decisions so far (title, link, one-line answer), turn any fog the answer made sharp into new decision tickets, and clear that fog from Not yet specified. A question the answer puts past the destination is out of scope: list it under Notes as "Out of scope: <question>", and it goes to Not now when the intent is written.
   Done when the ticket shows `Status: settled` with its Answer, `map.md` links it by title, and the run page is redrawn (`when-present.md`).

3. **Repeat** step 2 until no decision ticket is open. A Not yet specified line still too vague to ask once every ticket is settled is out of scope, listed in Notes like the others.
   Done when every decision ticket is settled and Not yet specified is empty.

4. **Collapse into the intent.** Destination becomes the Goal. Each settled decision becomes a Locked line citing its ticket (the owner's answer) or a Discretionary `R<n>` (auto). Each "Out of scope" line in Notes goes under Not now. Then go on at step 5 (interview) or at auto's step 3.
   Done when `intent.md` cites every decision ticket and the normal steps have resumed.

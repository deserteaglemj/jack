# Rulings and real stops

Two kinds of open decision come up in a run. A **real stop** is the owner's alone, in every mode. Everything else is a **ruling**: the agent decides, writes down why, and keeps going.

## Real stops

A real stop is any step that would:

1. **Spend money**: a purchase, a payment, a paid service or API run the request did not budget.
2. **Message or post to other people**: email, chat, a comment, a review on someone's pull request, a social post, and any calendar invite or event that notifies or includes anyone else. An event on the owner's own calendar with no invitees is not a real stop ("Calendar" in `when-present.md`).
3. **Publish or deploy**: push to a remote, release, publish a site or package, change live data.
4. **Delete for good**: anything with no restore path. Local files go to the Trash (`/usr/bin/trash <path>` on a Mac), which is not a real stop.
5. **Change an account, terms or permission**: sign up, accept terms, grant access, change settings or permission files.
6. **Touch a secret**: read, write, move or print a token, key, password or cookie.

A real stop is never ruled on and never done, whatever the mode. Instead:

- The step becomes its own ticket, `Status: blocked`, `Waiting on: the owner: <the exact action, its target, and why the work needs it>`. The line states the action and nothing more: never add what you could do if allowed ("I can send it if...", "say go and I will..."). That is an offer, and a run never makes one.
- Work that comes before the stop and does not need it is a separate ticket that the stop ticket is blocked by.
- The run goes on with every other ticket.

Done when no ticket's work includes a real stop and each stop has its own blocked ticket.

## Locked, discretionary, deferred

- **Locked**: the owner said it, or the request text or a project file states it (principles, README, docs, an earlier run's `intent.md` Locked lines). Cite the source. The agent never overrides a locked decision.
- **Discretionary**: anything else that would change the build. The agent rules on it.
- **Deferred**: left out on purpose. It goes under Not now and is not built.

An earlier run's rulings are precedent, not locked: follow one unless the new request contradicts it, and record the follow as a ruling that cites it.

## Rulings

A ruling is due whenever the agent:

- answers a builder-check question itself (auto mode),
- picks between options the request and files leave open,
- deviates from a ticket, the plan or `facts.md` for any reason.

How to rule:

1. Look first: files, git, docs, tools and past runs settle most questions. A question a file answers is a fact, not a ruling: cite it.
2. Prefer what the project already does. Between equal options, take the one cheapest to undo.
3. Never rule against a locked decision or a principle. That conflict is an intent gap: the ticket is `blocked`, `Waiting on: the owner`.
4. Write the ruling in `rulings.md` (template in `templates.md`) the moment you make it, with **why** and **cost if wrong**.
5. In auto and the size gate, a ruling that is costly to undo passes the pick challenge below before it counts.

Every ruling is listed in the run's final message. Done when every self-made decision of the run has an `R<n>` entry.

## Pick challenge

Every pick must be the real best option, so each one faces the strongest case for another option before it counts.

**What is challenged:**
- In the interview: every recommended answer in a round (and the map's decision questions), before the round is sent; and every pick under Decide now on the approval card (interview skill, steps 6 and 7), before the card is sent.
- In auto and the size gate: every ruling that is costly to undo, before it is written as final. **Costly to undo** means it changes a data shape, a public interface or a dependency; spends money or more than an hour of work; or is hard to reverse for any other reason. The research pick (`research.md`) is judged by the same test.

**Steps:**

1. **Challenge.** Start one fresh helper per round, with no forked history. Give it `research.md` and the round's draft picks, numbered, and this brief: "For each pick, argue for the best other option as strongly as the evidence allows. Then give a verdict per pick: keep or change, with the reason. Return one block per pick: Pick <n>, Opposing case, Verdict, Reason." A helper that fails or returns a block short follows "Subagents" in `when-present.md`.
   Done when every pick has its block: opposing case, verdict, reason.
2. **Weigh.** A keep stands. A change whose reason a line of `research.md` answers is answered: name that `F<n>` and keep the pick. A change you cannot answer from `research.md` changes the pick to the helper's option, and the round's recommended answer with it, before anything is sent or ruled.
   Done when every change verdict is either answered by a named `F<n>` or has changed its pick.
3. **Record.** For a ruling, add a line under its `R<n>` entry in `rulings.md`: `Challenge: <the opposing case in one sentence>. Verdict: keep | change, <reason>. Result: kept (answered by F<n>) | pick changed to <option>`. For an interview pick, which is not a ruling, add a `C<n>` entry (`templates.md`) with the same parts and the question it belongs to.
   Done when every challenged pick has its `Challenge:` line or `C<n>` entry.

**Without a helper tool:** do the same pass yourself, in a separate pass that reads only `research.md` and the draft picks and argues the other side of each. Record it as a ruling, `R<n>: pick challenge done without a helper`, plus the `Challenge:` lines or `C<n>` entries as above.

Done when every pick the round or ruling needs is challenged, weighed and recorded.

## Questions to the owner

- **Interview mode**: the owner answers the question rounds, then approves once, on the approval card that ends the interview, or by his yes to the last round when it leaves nothing open (interview skill, step 7). That approval covers the intent and the ticket list. After it, ask him nothing.
- **Auto and size gate**: ask him nothing at any point.
- In every mode, a run never ends on a question. A stop is reported as a statement: "Waiting on the owner: <action>".

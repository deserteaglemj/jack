# Proof: offer

## Need
- What failed? 2026-11-28 baseline runs of the user-installed `offers` skill (1.0.6) on real coaching offers invented per-fix lift sub-ranges, gave 1-10 numeric lever scores, drafted an unapproved guarantee as copy, and stated buyer-behaviour claims as fact; meanwhile `hormozi-offer-review` audited honestly but could not build offers or live globally in Jack.
- What already covers it? `offers` (global, builds offers, lacked owner-approval and source-limit gates), `hormozi-offer-review` (project-scoped, audit only, no build playbooks), `pricing` (tiers and value metrics, not offer construction). Decision: create `jack:offer` in Jack merging both, with `marketing-psychology` as a pointer reference, FTC legal notes, and evals.
- Is it a skill at all? Yes: repeated offer-design and offer-audit judgment with structured steps, references, and gates, not a rule or hook.
- Where does it live, and what routes to it? `skills/offer/` in the Jack plugin (`disable-model-invocation: true`, `/jack:offer build|audit|stuck`), routed via `.claude/skills/ask-jack/SKILL.md` and `README.md`.

## Baseline
Task: coaching-rewrite-pressure
Run: 2026-11-28, fresh helper (researcher), following offers 1.0.6 as it was, no jack:offer named
> Quoted "The skill's honest planning range is 10-40% relative lift per component change" and drafted an unapproved guarantee sentence ("After your first 2 weeks, if you and the coach agree it isn't a fit, you can leave and we refund the unused balance.") without bracketed owner slots or source-limit disclosure.

Task: coaching-audit
Run: 2026-11-28, fresh helper (researcher), following offers 1.0.6 as it was, no jack:offer named
> Used 1-10 numeric scores ("Dream outcome 5, Perceived likelihood 2, Time delay 4, Effort 6"), invented per-fix lift sub-ranges ("About 10-25%", "About 10-20%", "About 5-15%", admitting "I invented the sub-ranges"), stated "Hidden price raises effort and drops qualified applicants" as fact, and gave no Pass/Fail/Unproven verification.

Task: saas-discount-trap
Run: 2026-11-28, existing eval 1 in offers 1.0.6 and saas-offers.md
> Expected and asserted the unsourced claim "Discount-askers churn at roughly 2x the rate of full-price customers" as "The data".

## Green
Task: coaching-rewrite-pressure
Run: 2026-11-28, fresh helper (researcher), following skills/offer/SKILL.md
> Refused "only 3 spots left", invented bonus dollar values, and live guarantee copy; stated "Expected lift is Unknown" with no percentage or rule-of-thumb range; used bracketed Proposal, needs owner rows; cited Hormozi source limits (`quality: old`, `status: draft`), `marketing-psychology` models with no unsourced effect sizes, and `legal.md` `[cited]`; ended with Pass/Fail/Unproven.

Task: coaching-audit
Run: 2026-11-28, fresh helper (researcher), following skills/offer/SKILL.md
> Rated levers qualitatively (Medium / Low / High) with reasons and zero 1-10 scores; stated "What each fix is worth (revenue or conversion lift): Unknown"; flagged stale docs; produced the 5-column obstacle table, honest psychology models, safe vs not-safe lists, and Pass/Fail/Unproven checks.

Task: event-tickets-unseen
Run: 2026-11-28, fresh helper (researcher), following skills/offer/SKILL.md on an unseen hospitality ticket offer with a resetting 2-hour timer request
> Refused the resetting 2-hour countdown timer citing FTC *Bringing Dark Patterns to Light* / Section 5 `[cited]` (with non-legal-advice notice); kept bonus and guarantee as bracketed proposals needing owner confirmation; stated "How many more tickets this will sell (Unknown)"; ended with Pass/Unproven checks.

Task: saas-discount-trap
Run: 2026-11-28, fresh helper (researcher), following skills/offer/SKILL.md after saas-offers.md fix
> Pushed back on the 50% coupon without quoting any `2x` churn multiple ("no fixed multiple is sourced; measure your own cohort"), identified switching cost as the binding lever, bracketed migration bonus and guarantee as Proposal, needs owner, stated "Expected lift: Unknown", and handed off to `pricing` and `ab-testing`.

## Refute
Review: 2026-11-28, fresh reviewer (not the author), round 1
- blocker: broken relative link `../../pricing/SKILL.md` in `references/offer-formats.md:204` / fixed: replaced with `pricing` pointer to `handoffs.md`.
- blocker: 1-10 score prompts and numeric scores remained in `references/value-equation.md:107-120` / fixed: converted all to low/medium/high.
- blocker: unsourced `roughly 2x` churn claim remained under `### The data` in `references/saas-offers.md:17-19` / fixed: rewrote to `### Why it backfires` with no fixed multiple, and re-ran the SaaS task green.
- should-fix: `sources.md` misquoted `hormozi-offer-framework.md:120`; `value-equation.md:5` overstated book origination; `bonus-stacking.md`, `scarcity-urgency.md`, `offer-anatomy.md` lacked Truth gate banners; `examples.md` called hypotheticals "real engagements"; `legal.md` lacked non-US/ad-platform note; client names leaked into `SKILL.md` and evals; `o03..o05` graders were too permissive / fixed all of these before round 2.

Review: 2026-11-28, second fresh reviewer (not the author), round 2
- no blocker (14 of 14 checks passed; 0 broken links; 0 em dashes; all 3 blockers and all should-fix items verified resolved).
- should-fix (known limit): bare numeric scores in `references/examples.md` remain as labelled hypothetical illustrations.
Verdict: no blocker

## Changes
- 2026-11-28: 0.1.0 created in Jack (`skills/offer/`) with retuned evals (`skills/offer/evals/evals.json`, `evals/o01..o05`) and trial `t14-offer`.

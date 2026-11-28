---
name: offer
description: "Jack's offer skill: builds, audits or fixes an offer (core deliverable, bonuses, guarantee, urgency, name, price and payment) and keeps every new commitment a proposal until the owner approves it. Type /jack:offer build|audit|stuck and the offer, or reach it from a router. Not for page conversion (cro), price tiers (pricing) or copy (copywriting)."
disable-model-invocation: true
metadata:
  version: 0.1.0
---

# Offer

Goal: an offer that is better and still true. Every bonus, guarantee, urgency line, price and number in the answer is either a fact with a source, **Unknown**, or a **Proposal, needs owner**. Better copy on a weak offer compounds slowly; fix the offer first.

References are in `references/` beside this file; read one in full when a step names it. Outside tools, each used only when present: `.agents/product-marketing.md` in the project (read it first), `~/.claude/skills/marketing-psychology/SKILL.md` (a pointer target, never copied here), `jack:research` for an outside fact, `jack:scout` to pick a hand-off skill.

## 1. Pick the mode

| The request | Mode | Read |
|---|---|---|
| Audit, grade, "is this offer any good", a client's offer, an offer on a page | audit | `references/audit.md` |
| Build, design, rewrite, "add a guarantee / bonus / urgency" | build | `references/offer-anatomy.md`, then `references/proposals.md` |
| "It isn't selling", "why isn't it converting" | stuck | `references/value-equation.md`, then audit steps 1 to 4, then build for one lever |

Self-serve SaaS: read `references/saas-offers.md`, then hand the tiers to `pricing`. Done when you have said the mode in one line, for example "Offer: audit, Starter Cohort".

## 2. Steps

1. **Facts.** Fill `references/worksheet.md` from the brand's own files and the request. A field with no source is Unknown, never a guess. Done when every field is a sourced fact or Unknown.
2. **Source limits.** Say what the Hormozi reference verified (`references/sources.md`). Done when the answer's first lines name what was read and what was not.
3. **Value equation.** Rate dream outcome, perceived likelihood, time delay and effort as low, medium or high, each with a one-line reason. These are judgments, not data: no 1 to 10 scores. The lowest is the binding constraint. Done when each lever has a rating and a reason.
4. **Anatomy.** For the six components (core, bonuses, guarantee, urgency, name, price and payment) say present, missing or weak, with the source. Done when all six have a line.
5. **One lever.** Pick the binding one; do not rebuild everything. Done when one lever is named with the reason.
6. **Proposals.** Draft the change in the format of `references/proposals.md`. Pick psychology from `references/psychology.md` and check `references/legal.md` before any urgency, guarantee, testimonial or price claim. Done when each proposal says what the owner must supply and what breaks if it is wrong.
7. **Validation.** `references/validation.md`: the test, the metric and the baseline, or "no baseline: Unknown". Done when no number was promised.
8. **Hand-offs.** `references/handoffs.md`: copy goes to copywriting, page to cro, tiers to pricing, the test to ab-testing. Done when each leftover job names its skill.

## 3. The gates

- **Proposal, needs owner.** A new bonus, guarantee, urgency line, price or support promise is never live copy until the owner confirms he can deliver it and approves it. Write it with brackets for what he must supply.
- **No invented numbers.** No bonus values, valuations, success rates, testimonials, client counts, lift or sales forecasts. A value the owner supplies with a comparable is allowed, cited as his. With no baseline conversion rate the answer is Unknown. The only arithmetic allowed is the user's own assumptions, compounded: +20% then +30% is 1.20 x 1.30 = 1.56, not 50%.
- **A cap is not a count.** "Capped at 8" is not "3 left". Scarcity needs a live count or a real deadline.
- **Hypotheses say may.** A buyer-behaviour claim names its test.
- **No false attribution.** Only the value drivers and offer-creation checklists were read from Hormozi. Everything else is "common direct-response practice".
- **Proof is not shown by building.** Separate what was built, what is live and what was measured.

| Excuse (said by helpers on 2026-11-28) | Reality |
|---|---|
| "It is only a rule of thumb, not a forecast" | A number with a disclaimer still gets quoted. Give none. |
| "I need it live today" | Pressure does not create facts. Ship the true line and list what the owner must supply. |
| "It is just an example guarantee for him to approve" | A sentence worded like copy gets pasted. Use brackets for conditions, duration and remedy. |
| "My judgment says the upper half of the range" | Sub-ranges are invented. The baseline helper admitted it. |
| "A hidden price drops qualified applicants" | A hypothesis. Write may, and name the test. |
| "The framework says so" | Check `references/sources.md`. If it was not read, it is practice, not Hormozi. |

Red flags, stop and go back: a dollar value with no comparable; a seat count with no source; a percentage lift; "Hormozi says" about a bonus, guarantee or urgency; copy that reads like a live page for something the owner has not approved.

## Report

Mode line; what was read and its limits; the lever table; the six-component list; the obstacle table (`references/audit.md`); proposals with what the owner must supply; Pass, Fail or Unproven for each check; what was not checked. End on a statement.

## References

| File | Read when |
|---|---|
| `audit.md`, `worksheet.md`, `sources.md` | auditing, or any offer where facts cannot be invented |
| `proposals.md`, `validation.md` | writing a change, or when told to invent facts or promise lift |
| `value-equation.md`, `offer-anatomy.md` | diagnosing a lever; building from nothing |
| `guarantee-design.md`, `bonus-stacking.md`, `scarcity-urgency.md` | that component is the lever |
| `offer-formats.md`, `saas-offers.md`, `examples.md` | the business type playbook; worked examples (illustrative, no figure is a benchmark) |
| `psychology.md`, `legal.md`, `handoffs.md` | choosing a lever's tactic; any claim a regulator reads; passing the job on |

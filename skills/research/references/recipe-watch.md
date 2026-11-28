# What is new since last time

Local file (Claude, 2026-11-17): keep it when this skill is updated. Method from makerskills radar (Corey Haines, MIT): rerun the same inputs, drop what was already seen, report only the change.

Use when the owner asks what changed on a topic he already researched ("anything new on X", "update the X brief"). It runs when he asks; it has no schedule.

1. **Find the last run**: `rg -l "<topic words>" ~/projects/*/outputs/research/INDEX.md`, then open that run's `brief.md`. No earlier run: this is a light or deep job, see the router.
2. **Take its Rerun inputs** (queries, handles, URLs) and set the window to start at the brief's `date`.
3. **Run those inputs again** through the same recipes, with the light call cap. Filter X results by `created_at`, never by position (`ladder.md`).
4. **Drop what is already known**: any URL in the old `sources.jsonl`, and any result dated before the old brief.
5. **Score from metadata before full-fetching**: score each new hit 1 to 5 against the brief's question and decision, with a mandatory 1-clause reason (never "relevant to your interests"): `5` directly actionable or changes the brief's answer; `4` strong match with genuinely new information; `3` on-topic but restates what is already known; `2` tangential; `1` noise or promo. Full-fetch only items scored 4 or 5; note the count of lower-scored skipped items under Not checked.
6. **Report the change** in the light brief shape from `output-shape.md`: Answer says what changed, or "nothing new since <date>"; each finding is marked new, changed or contradicts the earlier brief (with the old finding's wording) and carries its 1-5 score and 1-clause reason.
7. **When a finding changes the earlier TL;DR**, say so first and offer a deep rerun. A deep rerun adds its notes to the same knowledge agent (`deep-feed.md`).

Done when the reply separates new from already known and names the date of the brief it compared against.

# Light research: a quick find, lookup or comparison

Local file (Claude, 2026-11-17): keep it when this skill is updated. The cap and the deep-mode signs come from the bake-off of 2026-11-17 (three test questions each reached a usable answer by call 3).

Light is the default. One agent, at most **4 tool calls** that search or fetch, a brief in chat. Helpers, a run folder and memory notes belong to deep mode.

1. **Check what he has** when the topic is his own work, a client or a tool he uses: one claude-mem `search`. It does not count toward the cap.
2. **Plan the calls before the first one**: what would answer the question, and which single source is most likely to hold it (the official page for a fact, each tool's own docs plus one independent test for a comparison, a marketplace listing for a product). A comparison keeps one of the four calls for a source that is independent of every vendor (a test, review or forum thread): with three or more tools, let one search cover the vendors' own pages so that call is left.
3. **Search, then fetch only what could change the answer.** Score each hit from its title and snippet first. Tools in the order `ladder.md` gives: `search.py` with the question plus one `--query` rewording and any date or domain filter is one call, and `read.py --query` prints only the passages that match. A link in the question goes through `recipe-read-link.md`; recent talk through `recipe-buzz.md`.
4. **Stop at the first usable answer or at call 4**, whichever comes first.
5. **Write the brief** in the light shape from `output-shape.md`: the answer first, each finding with its source number, each source with its date, and Not checked naming what the run left out.
6. **Check it**: `python3 -I ~/.jack-local/scripts/research_check.py --light -` with the brief on stdin. Done when it prints `ok light brief`.

## Offer deep mode when

Say so in the brief's Not checked section and offer a deep run when any of these shows up:

- Two sources disagree on a number the answer needs, and no dated primary source settles it.
- The only evidence for a comparison is a vendor's own benchmark.
- The question asks for a ranking, a trend or "top sellers", and single listings cannot answer it.
- The primary page's dates are inconsistent, or prices differ between snapshots.
- The primary source sits behind a login, so only summaries of it remain.
- Call 4 is spent and the question is still open.

A decision with money or a client riding on it starts in deep mode: see the router.

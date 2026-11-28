# Recent buzz: what people are saying lately

Local file (Claude, 2026-11-17): keep it when this skill is updated. Order set by the bake-off of 2026-11-17 on one topic: last30days alone put 8 of 16 items inside the 30-day window, last30days fed with X posts put 19 of 19, a Firecrawl search put 3 of 10 and returned almost no posts by people. Firecrawl stays out of this job.

Use for "what are people saying about X", sentiment on a product, person or company, or a check before a call. The engine is the hidden last30days skill: read `~/.claude/skills/last30days/SKILL.md` in full first. It runs in its privacy-safe keyless mode here: public sources only. Its optional setup steps exist to add API keys, browser cookies and a Reddit login, and none of those are wanted, so do not start them; if a run seems to need one, stop and tell the owner what it would unlock. The two flags in the command below are the engine's own switches for turning browser-cookie reading off.

## 1. Plan

Write a plan file in the session scratchpad: an `intent`, and one to three `subqueries`, each with `label`, `search_query`, `ranking_query`, `sources` and `weight`. The last30days skill shows the full plan shape.

## 2. Free run

```
LAST30DAYS_CONFIG_DIR="" FROM_BROWSER=off /usr/local/bin/python3.13 ~/.claude/skills/last30days/scripts/last30days.py "<topic>" --no-browser-cookies --emit=compact --save-dir=<folder> --plan <plan.json>
```

- `--save-dir` is a scratchpad folder in light mode and the run folder in deep mode, never `~/Documents`.
- A topic that is a theme, with no single account behind it, also needs `--no-x-handle="<why there is no handle>"`. A person, company or product with an account gets `--x-handle=<handle>`. Without one of the two the engine exits 2.
- Allow 300000 ms.

Keyless, it returns YouTube (dated, with views and likes), web pages (often undated), Hacker News, GitHub and Polymarket. Its own Reddit search is blocked on this network.

## 3. Feed it what it cannot reach

Each lane below is optional. Add one when the topic lives on that platform, then run the engine again with the flag.

| Lane | How to collect | Feed flag |
|---|---|---|
| X | ScrapeCreators `v1_twitter_search_posts`, one or two pages (paid: read `~/.claude/skills/scrapecreators-api/SKILL.md`, state the credit count, get the owner's yes). It finds posts that Google has indexed, so the newest can be missing. | `--x-posts <file>` |
| Reddit | Thread URLs from `agent-reach reddit search "<topic>"` that fall inside the window | `--reddit-threads <file>` (50 at most) |
| TikTok, Instagram | `recipe-social.md`. The engine has no flag for these: report them beside its output | none |

X file (`likes`, `reposts`, `replies`, `quotes` are numbers; dedupe on `id`):

```json
{"schema": "last30days-x-posts/1", "topic": "<topic>", "window": {"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"},
 "provider": "<where the posts came from>", "status": "ok",
 "calls": [{"lane": "topic", "handles": [], "posts": [
   {"id": "<numeric post id>", "author_handle": "<handle>", "created_at": "<UTC ISO time>", "text": "<post text>",
    "likes": 0, "reposts": 0, "replies": 0, "quotes": 0}]}]}
```

Reddit file: `{"schema": "last30days-reddit-threads/1", "topic": "<topic>", "threads": [{"url": "<thread url>"}]}`

## 4. Read it like evidence

- Keep items dated inside the window; list undated pages apart, as background.
- Mark paid posts (`#ad`, affiliate links) and joke posts with high reach: they are noise, and say so.
- Give each kept item its platform, author, date, counts and link.

In light mode the result goes into the light brief from `output-shape.md`. In a deep run each kept item is a source of type `social` with its own note.

Done when the reply says which platforms returned items, which returned none and why, and how many items fall inside the window.

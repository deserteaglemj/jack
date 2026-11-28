# Tool ladder: which tool to try first

Local file (Claude, 2026-11-17): keep it when this skill is updated. The orders come from the bake-off of 2026-11-17 (one test per platform; results in `~/.jack-local/.scratch/research-merge/bakeoff.md`). Reorder a row when a rung fails twice in real use.

**Local helpers.** Any command or file under `~/.jack-local/`, and any other absolute path outside this plugin (a Python under `/usr/local/bin`, `~/.local/share`, `~/.venvs`, another skill's folder), comes from the author's setup and does not ship with Jack. When the path is missing, skip that rung and use the next one (the `agent-reach` command, then the session's web tools). Put your own helpers there to use those rungs.

## The rule

1. **Local and free first**: the `agent-reach` command, public APIs through `curl`, `yt-dlp`, `pdftotext`.
2. **Free hosted next**: the Exa search and fetch tools, then WebSearch.
3. **Paid last**: ScrapeCreators (1 credit a call), Firecrawl (1 credit a page, a PDF costs a credit per page), DataForSEO. Before the first paid call say what it returns that the free rungs did not, the credit count, and get the owner's yes for that amount. A deep run's budget line can carry that yes.

Take the first rung that returns the part asked for. Body, comments, counts and dates are separate parts: a rung that returns the body can still miss the comments. On `NEED_LOGIN`, a captcha or a rate limit, stop that rung and take the next; say what a login would unlock.

## Web

| Job | Try in this order |
|---|---|
| Read a page | `python3 -I ~/.jack-local/scripts/agent-reach/read.py "<url>" --query "<what you need from it>"` (tries every free rung itself, prints the outline and the matching passages, keeps the full text in a 7-day cache file it names); `agent-reach read "<url>"`; Exa fetch; Firecrawl scrape (paid) |
| Search the web | `python3 -I ~/.jack-local/scripts/agent-reach/search.py "<question>"` (see "Search command" below); `agent-reach web search "<query>" --limit 10` (no filters); Exa search; WebSearch; Firecrawl search (paid, no dates) |
| A long PDF or book at a URL | `read.py` with `--query` (Exa fetch first, then `pdftotext`; prints passages, never the whole file); Firecrawl PDF parser (paid per page) |
| Crawl a whole site (docs, a help center) | `~/.venvs/scrapling/bin/python -I ~/.jack-local/scripts/agent-reach/crawl.py "<start url>" --limit 50` (Scrapling's own spider: same host only, obeys robots.txt, free; saves every page into the cache `read.py` uses and prints one line per page, so `read.py "<page url>" --query "..."` then answers from the cache; 44 pages of docs.tavily.com took 9.7 s on 2026-11-23); Firecrawl crawl (paid, a credit a page) |
| A page that is gone | `read.py` checks for a not-found page and falls back to the Wayback snapshot, marked `ARCHIVE COPY` with its date. By hand: `curl -s "https://archive.org/wayback/available?url=<encoded url>"`, then read the snapshot. `agent-reach read` alone can return `ok` on a 404 page |
| GitHub | `agent-reach github search` or `read`; `gh` for issues, pull requests and code |

### Search command

Local (Claude, 2026-11-22; tests and numbers in `~/.jack-local/.scratch/agent-reach-upgrade/`). `search.py` runs on Exa's free keyless search plus Tavily as a second index (since 2026-11-23: the signed-in `tvly` CLI, one call per search, free plan of 1,000 a month; skipped with `--category`, and a note on stderr when it fails), merges and dedupes the wordings and both indexes (a result both found ranks first), moves low-quality hosts down (`source_rules.json` beside it), and prints at most 8,000 characters: title, host, date, link and one matching excerpt per result. Repeats within 24 hours come from its cache.

- More than one wording in one call: `--query "<other wording>"` (repeatable). A result found by two wordings ranks first. Start wide, then narrow with filters.
- Exact filters, not words in the query: `--after YYYY-MM-DD`, `--before YYYY-MM-DD`, `--domain host ...`, `--exclude-domain host ...`, `--category` (company, publication, news, pdf, github, personal site, people, financial report).
- `--format detailed` for longer excerpts, `--json` for a script, `--no-cache` for a fresh run, `--limit` 1 to 10 per wording.
- The header's "answered by" names the index that answered (2026-11-23). Exa's keyless server has a daily allowance: once it is used up (a 429 with a long Retry-After) `search.py` skips Exa until the time on stderr, Tavily answers alone (date and domain filters still apply), and ddgs answers only when Tavily has nothing (no date or category filter). Exa is never retried or waited on. While the keyless allowance is blocked, `search.py` and `read.py` call Exa with the owner's free account key when it is available (`EXA_API_KEY`, or the 1Password Environment `agent-tools`); the key spends that account's free credits ($0.007 a search, $0.001 a page read), so it is never used while keyless works. With Exa out, expect weaker results on hard questions (bench 9 of 13 against 13 of 13).
- Searches can run in parallel: a shared lock keeps Exa calls 0.5 s apart. A repeated `--domain` or `--exclude-domain` keeps every host. The header also counts the Tavily calls `search.py` made this month (free plan: 1,000).
- `--domain x.com` returns nothing: X posts need the X route in Social.

WebSearch's own summary can be wrong on a number: in the bake-off it gave a figure the vendor's page does not contain. Read the primary page before quoting a number from any search summary.

## Social

| Platform | Free rungs, and what each returns | Paid rung, and what only it returns |
|---|---|---|
| Reddit | Checked 2026-11-23. Find threads: `python3 -I ~/.jack-local/scripts/agent-reach/search.py "<query>" --domain reddit.com` (2.8 s). Read one: `agent-reach reddit read "<thread url>"` (6.6 s): post and part of the comments (15 in the test, under `raw.comments`). Second read: `scrapling extract fetch` on the `www.reddit.com` thread link (about 2,200 words, 14 to 17 s; `old.reddit.com` asks for a login). Subreddit feed: `curl -s "https://www.reddit.com/r/<sub>/new/.rss"` (post text only). `agent-reach reddit search` fails: see "Not working on this Mac" | `v1_reddit_post_comments`: every comment |
| V2EX | Checked 2026-11-23. No search action: find threads with `search.py "<query>" --domain v2ex.com`, then `agent-reach v2ex read "<thread url>"` (1.3 s): post and replies. Browse: `agent-reach v2ex node <node>` and `agent-reach v2ex hot` | none |
| Xiaohongshu | Checked 2026-11-23. `xiaohongshu-claude.md` first. `agent-reach xiaohongshu search "<query>"` (5 notes, 15 s), then `agent-reach xiaohongshu read "<note url with xsec_token>"` (23.5 s): body, likes, collects, comments and tags. Use the link the search returned: it carries the token | none needed |
| Bilibili | Checked 2026-11-23. `agent-reach bilibili search "<query>"` (5 videos, 2.4 s). `agent-reach bilibili read "<video url>"` (1.1 s): title, and under `raw` the description, duration, owner and stats. Transcripts: no free route (2026-11-23), the subtitle action needs a saved Bilibili login. Fix, for the owner to decide: he signs in to Bilibili | none |
| Hacker News | `curl -s "https://hn.algolia.com/api/v1/items/<id>"`: story and every comment | none |
| Bluesky | `getPostThread` through `curl` (see `recipe-read-link.md`): post, counts, most replies | none that works |
| Mastodon | the instance's `/api/v1/statuses/<id>` and `/context` | none |
| X, one post | `curl -s "https://api.fxtwitter.com/<user>/status/<id>"`: text and counts, no reply text | none needed |
| X, search | `agent-reach twitter search "<query>" --limit 10` (needs an X sign-in in the Agent Reach browser): recent posts with text, author, date, and likes, replies, retweets and views under `raw`. Always filter by `created_at`, never by position (pinned and high-engagement old tweets appear out of order). On `NEED_LOGIN` the session expired: ask the owner to sign in again (`agent-reach login twitter` opens the page in the Chromium window); meanwhile Exa search finds a few post links without counts | `v1_twitter_search_posts`: posts with counts, from what Google indexed, so recent posts can be missing |
| TikTok | Exa search finds video links without counts | `v1_tiktok_search_keyword`: 30 videos with captions, dates and counts |
| Instagram | Checked 2026-11-23. `instagram-claude.md` first. Find links: `search.py "<query>" --domain instagram.com`. Profile: `agent-reach instagram profile <handle>`: bio and counts. Reel: `yt-dlp --skip-download --dump-single-json "<reel url>"` (1.4 to 1.9 s): caption, uploader, title, like count. Post: `scrapling extract fetch "<post url>" <out file> --ai-targeted` (2.0 to 2.7 s) or `<post url>/embed/captioned/`: the short caption only. Full post text and comments: no free route (2026-11-23). Fix, for the owner to decide: the logged-in opencli read in `instagram-claude.md`, or the paid rung | `v1_instagram_profile`: bio plus recent posts with counts. `v1_instagram_post` and `v2_instagram_post_comments`: full post and its comments |
| YouTube | `agent-reach youtube search`. Captions (2026-11-23): `python3 -I ~/.jack-local/scripts/agent-reach/captions.py "<video url>"` (English tracks only, one retry after HTTP 429; 12,151 words in 3.9 s in its live run). Not `agent-reach youtube subtitle`: see "Not working on this Mac". No captions: `recipe-video.md` | `v1_youtube_video_comments` when comments are the question |
| Facebook | Checked 2026-11-23. Find links: `search.py "<query>" --domain facebook.com` (10 results). Public page post: `scrapling extract fetch "<post url>" <out file> --ai-targeted` (caption, 244 words, 4.0 s); `stealthy-fetch` returns more of the page (1,451 words, 5.4 s). Public video: `yt-dlp --skip-download --dump-single-json "<video url>"` (about 1 s): title, description, uploader, view count; no like count. Comments and group posts: no free route (2026-11-23). Fix, for the owner to decide: a Facebook sign-in, or the paid rung | `v1_facebook_post_comments`, `v1_facebook_group_posts` |
| LinkedIn, Threads | `agent-reach read "<url>"`; the channel table in the skill file lists which need a login | the matching ScrapeCreators route |

Reddit check: `ok=true` does not prove a thread came back (upstream issue #964; on 2026-11-22 a wrong thread link returned `ok=true` with an unrelated news line). Before trusting it, confirm the text holds the thread title and its comments.

The paid routes are tools of the ScrapeCreators connector: read `~/.claude/skills/scrapecreators-api/SKILL.md` before the first one.
Capped helper (2026-11-23): `python3 -I ~/.jack-local/scripts/agent-reach/paid.py <route> <url> --cap N [--no-cache]`. Routes: `instagram-post`, `instagram-comments`, `facebook-post`, `facebook-comments`, `facebook-group-posts`, `linkedin-post`, `threads-post` (1 credit each; no Xiaohongshu route exists). It goes through Composio (never the shell key), logs every call to a ledger and refuses a call past the cap; `paid.py --balance` reads the balance for free. Single-post routes (`instagram-post`, `facebook-post`, `linkedin-post`, `threads-post`) are cached for 24 hours under `~/dev/cache/agent-reach/paid/posts/` (0 credits on a cache hit; pass `--no-cache` to bypass); comment and group-post routes are never cached. N is the total the owner has said yes to today: the cap counts today's spend only, so a second yes the same day raises N (2 approved and used, 1 more approved: `--cap 3`). First live test: the Instagram and Facebook post routes returned the same 52-word caption the free route gets, and 0 comments on that reel.
Fast search (2026-11-23): `search.py "<question>" --fast` answers from the first single call (one Exa wording or one Tavily call) that has 5 results and does not wait for the rest; never cached. Use it for a quick lookup; use the default merged answer for research. While Exa's daily allowance is blocked, Tavily takes the first 4 wordings.
Unattended deep run (2026-11-23): `python3 -I ~/.jack-local/scripts/agent-reach/deep_run.py "<question>" [--max-usd 4] [--max-turns 120] [--paid-credits 0]` runs the deep recipe headless on the Anthropic API key (needs `ANTHROPIC_API_KEY` in your secrets manager), with its own tool list, then runs `research_check.py` and resumes once on a fail. No PDF, Rolodex or claude-mem steps. Proven 2026-11-23: 4 of 4 runs passed the check unattended, 69 to 189 s, $0.61 to $1.04 each.

## Not working on this Mac

Checked 2026-11-23 (query "deep research agent"; the working routes are in the Social table):
- Reddit search: `agent-reach reddit search` failed on both backends (opencli: HTTP 403; public-web: `RATE_LIMITED`), and Reddit's search RSS returned 404. `agent-reach reddit read` still works.
- YouTube captions: `agent-reach youtube subtitle` failed with HTTP 429 on the `zh-Hans` track (2.3 s). It asks for zh-Hans, zh, en and en-orig, does not retry, and after a 429 Agent Reach pauses its whole youtube channel for 3,600 s. `captions.py` asks for English only and returned the same video's captions.
- `agent-reach read` on Instagram and Facebook links: `RATE_LIMITED`, Agent Reach's own pause (it named a wait of 2,673 s), so no page was fetched.
- Instagram: `agent-reach instagram search` and `instagram posts` failed. Full post text and comments: no free route (2026-11-23). Fix, for the owner to decide: a logged-in opencli read, Instaloader (on this Mac, used only on his yes by name) or paid ScrapeCreators calls.
- Facebook: `agent-reach facebook search` timed out; `agent-reach facebook profile` returned a header with no text; Facebook's post embed said the post is no longer available. Comments and group posts: no free route (2026-11-23). Fix, for the owner to decide: a Facebook sign-in or paid ScrapeCreators calls.
- Bilibili transcripts: no free route (2026-11-23). They need a saved Bilibili login. Fix, for the owner to decide: sign in to Bilibili for Agent Reach.

Checked 2026-11-22:
- `agent-reach reddit read "<thread url>"` works (opencli backend, post and comments). Apply the Reddit check above.
- Still failing: `agent-reach check reddit --text` 0/2 (search and subreddit through opencli: `UPSTREAM_BROKEN`, Reddit's "blocked by network security" page on `/search.json` and `/r/<sub>/hot.json`, HTTP 403), so `doctor` shows reddit as broken. X search works since the owner's sign-in on 2026-11-23 (5 posts with counts).
- `agent-reach check` passed web (2/2), github (2/2) and youtube (3/3, subtitle included; the subtitle action failed the next day, see above).
- Scrapling browser modes now start (Playwright Chromium 1223 installed): `scrapling extract fetch` read example.com and tiktok.com. `www.tiktok.com/business/en` redirects to `ads.tiktok.com`, which fails TLS from this Mac for every client tried (`net::ERR_SSL_PROTOCOL_ERROR` in fetch and stealthy-fetch, curl error 35): use `agent-reach read` for that page.
- `read.py`'s browser rung tries `scrapling extract fetch`, then `stealthy-fetch` once when that fails, and keeps Scrapling's own error text; its "rungs before the one used" line shows how long each failed rung took (2026-11-23).
- `agent-reach read` on a 404 page returned `ok` with about 10,000 characters and no error: see "A page that is gone".

From 2026-11-17, not retested:
- Exa fetch fails on Reddit, Bluesky and Instagram pages.
- `agent-reach read` on a Bluesky post link returns the wrong page: use `getPostThread`.
- Scrapling's plain mode (`extract get`) failed on TLS (on the same TikTok page).
- Firecrawl refuses sub-pages of some social sites and bills a page even when the target is down.

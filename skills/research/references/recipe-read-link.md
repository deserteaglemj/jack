# Read a link

Local file (Claude, 2026-11-17): keep it when this skill is updated. Method from makerskills social-fetch (Corey Haines, MIT): free route first, one normalized shape, say what was tried when all routes fail.

Use when the owner pastes a link and wants what it says: a page, a post, a thread, its comments or a profile. Take the first route that returns the part he asked for (body, comments and counts are separate parts: check each).

## 1. Route by host

| Link is on | First route (free, no login) |
|---|---|
| Any web page, article or doc | `agent-reach read "<url>"`, then the web rungs in `ladder.md` |
| X | `curl -s "https://api.fxtwitter.com/<user>/status/<id>"`: text, likes, reposts, views, reply count |
| Bluesky | `curl -s "https://public.api.bsky.app/xrpc/com.atproto.identity.resolveHandle?handle=<handle>"` for the DID, then `curl -s "https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://<DID>/app.bsky.feed.post/<rkey>"`: post and replies |
| Mastodon | `curl -s "https://<instance>/api/v1/statuses/<id>"`, and `.../statuses/<id>/context` for replies |
| Hacker News | `curl -s "https://hn.algolia.com/api/v1/items/<id>"`: story and the full comment tree |
| Reddit | `agent-reach read "<url>"`; a subreddit's newest posts without comments: `curl -s "https://www.reddit.com/r/<sub>/new/.rss"` |
| YouTube, a podcast, any video | `recipe-video.md` |
| GitHub | `agent-reach read "<url>"`, or `gh` for issues, pull requests and files |
| Instagram | `instagram-claude.md` first |
| Xiaohongshu | `xiaohongshu-claude.md` first |
| LinkedIn, TikTok, Facebook, Threads | `agent-reach read "<url>"`, then `ladder.md` |
| A PDF or book file | `recipe-book.md` |

## 2. When the first route misses a part

Go down that platform's rungs in `ladder.md`. A page that is gone: `curl -s "https://archive.org/wayback/available?url=<encoded url>"`, then read the snapshot it names. A paid rung needs its cost stated and the owner's yes first.

Stop on a login wall, a captcha or a rate limit: report it and what a login would unlock. Switching accounts or retrying in a loop is off the table.

## 3. Return

For a post, give these fields, with `null` for any the route did not return (never a guess or a zero): platform, url, author handle and name, posted date, text, counts (likes, reposts, replies, views), links, the thread's other posts in order, and replies when he asked for them. Add the route that produced it and the fetch time.

For a page, give what he asked about it; with no question, a summary of five lines or fewer and the page's date.

When every route failed: list each route tried, why it failed, and what would unlock it.

Done when each part he asked for is either delivered or named as not reachable with the reason.

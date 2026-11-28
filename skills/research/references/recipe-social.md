# Exact social data

Local file (Claude, 2026-11-17): keep it when this skill is updated.

Use when the owner wants numbers or lists from a platform: an account's posts, a post's comments, top videos for a keyword, a creator's stats, a brand's ads. For what people are saying in general, use `recipe-buzz.md`; for one pasted link, `recipe-read-link.md`.

1. **Name the parts he needs**: which platform, which account, keyword or post, how many items, and whether he needs counts, comments or dates.
2. **Try the free rung** for that platform from the Social table in `ladder.md`. Instagram and Xiaohongshu have their own files to read first (`instagram-claude.md`, `xiaohongshu-claude.md`). In a deep run each channel has its own budget: 3 calls (1 to find, 2 to read), 45 seconds a call, then "budget spent" and the next channel (the Budget line in `recipe-deep.md`).
3. **When the free rung misses a part he needs**, the paid rung is ScrapeCreators. Read `~/.claude/skills/scrapecreators-api/SKILL.md` in full, then tell him the route, what it adds and the credit count (most routes cost 1 credit a call; check the balance with `v1_account_credit_balance` before and after) and wait for his yes. In the bake-off of 2026-11-17 the paid rung was the only one that returned: a keyword's top TikTok videos with counts, X search results with counts, an Instagram account's recent posts, and all of a Reddit thread's comments.
4. **Ask for the trimmed response** where the route offers it, and save large results to a file in the session scratchpad; read from the file, not from chat.
5. **Return a table**: one row per item with author, date, text or caption, counts (likes, comments, shares or reposts, views) and link. A count the route did not return is `null`, never 0. Add the fetch time: counts are a snapshot. Filter and sort X results by `created_at`, never by position (`ladder.md`).

Read-only: this recipe looks; it never follows, likes, comments or messages.

Done when each row has its date and link, the reply says which rung produced the data, and any paid credits used are stated.

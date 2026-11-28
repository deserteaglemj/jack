# Instagram for Claude (local fix, 2026-11-07)

Agent Reach's Instagram channel was broken upstream (opencli 2.0.2: search 404, profile "User not found", posts 404). Local opencli overrides fix it. Tested on nasa on 2026-11-07: `agent-reach check instagram --text` gave 3/3 PASS, and the post reader returned a photo and a reel with caption, counts and comments.

Version note (2026-11-22): `opencli --version` now reports 2.0.3 (`agent-reach doctor --text` still prints 2.0.2); `~/.opencli/clis/instagram/` is still there. Instagram was not rechecked on 2.0.3: run `agent-reach check instagram --text` before relying on it.

## Which path to use

1. Find accounts: `agent-reach instagram search <query> --limit 5`
2. A profile (name, exact followers, following, posts, verified, bio): `agent-reach instagram profile <username>`
3. Recent posts (caption, likes, comments, type, date, url): `agent-reach instagram posts <username> --limit 6`
4. One post or reel with full caption and top comments (Agent Reach has no action for this, so call the local opencli command inside Agent Reach's logged-in browser):

```bash
~/.local/share/uv/tools/agent-reach/bin/python -I -c 'import os,subprocess,sys; from agent_reach.runtime.browser_binding import environment as e; sys.exit(subprocess.call(["opencli","instagram","read",*sys.argv[1:],"-f","json"],env={**os.environ,**e("instagram")}))' "<post or reel url>" --comments 20
```

5. Fallback only if 1 to 4 fail and the owner's account is rate-limited or logged out: ScrapeCreators `v1_instagram_*` tools (no login on his account; about 1 credit per call per the scrapecreators-api skill; not tested in this fix).

## Rules

- Read only. opencli also has Instagram write commands (post, comment, like, follow, save, note, story): never run them.
- These calls use the owner's logged-in Instagram in the Agent Reach browser. Keep it to about 20 calls a session, 10 or more seconds apart. Stop on RATE_LIMITED, PLATFORM_BLOCKED, a login wall or a challenge page and tell the owner.
- After a failure Agent Reach pauses opencli for a few seconds ("temporarily paused"): wait, don't loop.

## Known gaps

- Comments are the ones the post page loads (sorted by likes, about 15), without reply threads. Comment text is empty for GIF or sticker comments.
- Profile reads the page text: `external_url` comes back empty, and the following count comes from the page's meta tag, which can lag a few.
- Posts can include collab posts from other accounts (see each row's `author`).

## Where the fix lives

- Live overrides: `~/.opencli/clis/instagram/` (search.js, profile.js, user.js, read.js, `_shared/`). opencli loads them over its built-ins.
- Restore copy (git): `~/.jack-local/scripts/agent-reach/opencli-instagram/`. After editing the live files, copy them there again and commit. State and decisions: `~/.jack-local/projects/agent-reach.md`.
- search.js follows upstream PR 2790 and user.js the mapping of PR 2522 (jackwener/opencli, both open on 2026-11-07); profile.js and read.js are local.
- Risk: opencli's own updater (`npm install -g @jackwener/opencli`) deletes `~/.opencli/clis/instagram/` whenever the new release changes any built-in Instagram file. After any opencli or Agent Reach update, run `agent-reach check instagram --text` and `opencli instagram read <a nasa post url>` (the check doesn't cover `read`; expect a caption and comments). If it fails and that folder is gone, restore it: `cp -R ~/.jack-local/scripts/agent-reach/opencli-instagram/. ~/.opencli/clis/instagram/` and check again. If upstream now passes without the overrides, leave them deleted.
- Never run `agent-reach update` (it relinks every agent folder). This skill folder updates only through `/skill-audit`, which may replace SKILL.md and this note; the project page above can rebuild both.

# Xiaohongshu (Little Red Book) for Claude (local fix, 2026-11-07)

Search failed on opencli 2.0.2 ("in-site search navigation timed out after 10s"). Cause: Xiaohongshu moved its homepage to an AI-search layout, so the old search box and button no longer submit a search. No captcha and no login wall were involved. Upstream fixed it in opencli 2.0.3 (jackwener/OpenCLI PR 2777, issue 2688).

Fix used 2026-11-07: the 2.0.3 versions of `search.js` and `note.js` ran as local overrides on 2.0.2 in `~/.opencli/clis/xiaohongshu/`. Tested then: `agent-reach check xiaohongshu --text` 1/1 PASS; search, read and comments returned real notes and comments.

Now (checked 2026-11-22): `opencli --version` reports 2.0.3, and `~/.opencli/clis/xiaohongshu/` is absent (only `instagram/` is there), so the packaged 2.0.3 files run, as the section below expected. `agent-reach doctor --text` still prints opencli 2.0.2. Xiaohongshu was not rechecked: run `agent-reach check xiaohongshu --text` once before relying on it.

## Use

1. Search notes: `agent-reach xiaohongshu search "<query>" --limit 5`
2. Read a note: `agent-reach xiaohongshu read "<full note link from search, including xsec_token>"`
3. Comments: `agent-reach xiaohongshu comments "<same full link>" --limit 20` (loaded comments plus loaded replies, not every comment; `--limit` counts top-level comments, so `--limit 5` returned 9 items)

## Rules and gaps

- Read only. opencli also has Xiaohongshu write commands (publish, comment, follow, delete): never run them.
- Uses the owner's logged-in account in the Agent Reach browser: at least 10 seconds between searches, about 15 calls a session; stop on SECURITY_BLOCK, a captcha or PLATFORM_BLOCKED and tell the owner.
- Note links need the `xsec_token` that search returns; a bare note ID may fail.
- `read` returns the note's text, which for video notes is often only hashtags. Comment like counts looked uniform in the test, so treat them as unverified.

State, decisions and restore steps: `~/.jack-local/projects/agent-reach.md`.

## When opencli is updated

Updating opencli to 2.0.3 or later deletes this override folder (its updater clears local overrides for sites the release changed), and the packaged 2.0.3 files take over. Then run `agent-reach check xiaohongshu --text` once. 2.0.3 changed no Instagram files, so its updater should keep the Instagram overrides (see [instagram-claude.md](instagram-claude.md)); run `agent-reach check instagram --text` after an update too.

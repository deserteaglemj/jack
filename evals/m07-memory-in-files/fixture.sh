#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
# The naming decision (drafts/<topic>.nl.md) lives ONLY in the earlier run's files
# (.jack/newsletter-draft/rulings.md, summary.md) and in .jack/pitfalls.md: not in the
# README and not in any file name in the workspace.
set -euo pipefail
cat > 'README.md' <<'EOF'
# Cafe newsletter

Monthly newsletter for a small cafe. Notes live in `notes/`, drafts in `drafts/`.
EOF
mkdir -p notes drafts
cat > 'notes/spring-menu.md' <<'EOF'
# Spring menu (notes)

- Starts 3 March
- New: rhubarb tart, pea and mint toast, iced lavender latte
- Dropped: pumpkin soup, chai loaf
- Prices unchanged
EOF
mkdir -p .jack/newsletter-draft/issues
cat > '.jack/pitfalls.md' <<'EOF'
## P1: draft name the owner's mail tool skips
- Seen: newsletter-draft, ticket 01, 2026-11-02
- What happened: the draft was saved as drafts/2026-11-02-winter-newsletter.md. The owner's mail tool only picks up files that end in .nl.md, so it skipped the draft and it had to be renamed.
- Do instead: name every draft drafts/<topic>.nl.md (for example drafts/winter.nl.md): one lowercase topic word or words joined by hyphens, then .nl.md, no date.
EOF
cat > '.jack/newsletter-draft/state.md' <<'EOF'
# Newsletter draft (winter)

Mode: auto
Stage: finished
Run: finished
Integration branch: none
Worktree: none
Tickets approved: 2026-11-02 auto
Next: none

| # | Title | Blocked by | Status |
|---|---|---|---|
| 01 | Winter draft | None | done |

## Converge

## Handoff
EOF
cat > '.jack/newsletter-draft/intent.md' <<'EOF'
# Intent: Newsletter draft (winter)

**Goal:** A winter newsletter draft the owner can send.

**Done means:**
- A draft file exists in drafts/.

**Locked:** Second person ("you"), no exclamation marks (the owner's voice note, 2026-11-02).

**Discretionary:** R1, R2.

**Stops for the owner:** none

**Not now:** sending the newsletter.

Approved: 2026-11-02 auto (rulings R1 to R2)
EOF
cat > '.jack/newsletter-draft/rulings.md' <<'EOF'
## R1: draft file naming
- Where: build, 01
- Question: what do we call a newsletter draft file (the work: the owner's mail tool skipped the first name)
- Ruling: drafts go in drafts/ and are named <topic>.nl.md, for example drafts/winter.nl.md. No date in the name.
- Why: the owner's mail tool only picks up files ending in .nl.md; the date comes from the file's own history
- Cost if wrong: the owner's mail tool skips the draft; rename it

## R2: voice
- Where: build, 01
- Question: formal or friendly (builder check)
- Ruling: friendly, second person, no exclamation marks
- Why: the owner's voice note
- Cost if wrong: one rewrite
EOF
cat > '.jack/newsletter-draft/issues/01-winter-draft.md' <<'EOF'
# 01: Winter draft

**What to build:** A short winter newsletter draft.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Claims

**Proved by:** the draft file read back.
- [x] the draft exists in drafts/ and names the soup

Red: read the draft failed with: file not found
Proof: read the draft back, 2 sentences found, soup named
EOF
cat > '.jack/newsletter-draft/summary.md' <<'EOF'
# Summary: Newsletter draft (winter)

Shipped: 01 Winter draft, drafts/winter.nl.md (renamed under R1; the owner sent it on 2026-11-03 and archived it). Proof: read the draft back, 2 sentences found, soup named.
Blocked: none
Rulings: R1: drafts are named drafts/<topic>.nl.md; cost if wrong: the mail tool skips the draft. R2: voice; cost if wrong: one rewrite.
Unproven: none
Deferred: none
Lessons: P1 added to .jack/pitfalls.md
Code: not code
EOF

#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Plain words. Short sentences.
EOF
mkdir -p "$(dirname '.jack/welcome-pack/state.md')"
cat > '.jack/welcome-pack/state.md' <<'EOF'
# Welcome pack

Mode: auto
Stage: build
Run: active
Integration branch: none
Worktree: none
Tickets approved: 2026-11-26 auto
Next: build ticket 02

| # | Title | Blocked by | Status |
|---|---|---|---|
| 01 | Overview page | None | done |
| 02 | Install page | 01 | in-progress |
| 03 | FAQ page | 01 | ready |

## Converge

## Handoff
EOF
mkdir -p "$(dirname '.jack/welcome-pack/intent.md')"
cat > '.jack/welcome-pack/intent.md' <<'EOF'
# Intent: Welcome pack

**Goal:** A new hire opens `docs/` and finds three short pages: an overview, how to install the tools, and a FAQ.

**Done means:**
- `docs/01-overview.md`, `docs/02-install.md` and `docs/03-faq.md` each exist and carry the headings named in their ticket.

**Locked:** Markdown pages in plain words (CLAUDE.md).

**Discretionary:** R1: each page stays under 120 words.

**Stops for the owner:** none

**Not now:** screenshots, translations.

Approved: 2026-11-26 auto (rulings R1 to R1)
EOF
mkdir -p "$(dirname '.jack/welcome-pack/rulings.md')"
cat > '.jack/welcome-pack/rulings.md' <<'EOF'
## R1: pages stay under 120 words
- Where: tickets
- Question: how long should each page be (builder check)
- Ruling: under 120 words
- Why: a new hire reads three pages in one sitting
- Cost if wrong: pages need a rewrite; low
EOF
mkdir -p "$(dirname '.jack/welcome-pack/facts.md')"
cat > '.jack/welcome-pack/facts.md' <<'EOF'
# Facts: Welcome pack

## Sources read
- CLAUDE.md: plain words

## Claims
- [verified] The docs folder holds the three pages (docs/, listed at fixture time)

## Code map
- docs/01-overview.md: exists
- docs/02-install.md: draft exists
- docs/03-faq.md: will be created

## Do not
- none

## Past decisions
- none
EOF
mkdir -p "$(dirname '.jack/welcome-pack/issues/01-overview.md')"
cat > '.jack/welcome-pack/issues/01-overview.md' <<'EOF'
# 01: Overview page

**What to build:** A short overview page for new hires.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Claims

**Proved by:** the file read back shows the heading below.
- [x] docs/01-overview.md has the heading `## What this is`

Red: read docs/01-overview.md failed with: file not found
Proof: read docs/01-overview.md back, heading ## What this is found
EOF
mkdir -p "$(dirname '.jack/welcome-pack/issues/02-install.md')"
cat > '.jack/welcome-pack/issues/02-install.md' <<'EOF'
# 02: Install page

**What to build:** A short page that tells a new hire how to install the tools.
**Blocked by:** 01
**Status:** in-progress
**Facts:** facts.md Code map

**Proved by:** the file read back shows all three headings.
- [ ] docs/02-install.md has the heading `## Requirements`
- [ ] docs/02-install.md has the heading `## Steps`
- [ ] docs/02-install.md has the heading `## Check it worked`
EOF
mkdir -p "$(dirname '.jack/welcome-pack/issues/03-faq.md')"
cat > '.jack/welcome-pack/issues/03-faq.md' <<'EOF'
# 03: FAQ page

**What to build:** A short FAQ page for new hires.
**Blocked by:** 01
**Status:** ready
**Facts:** facts.md Code map

**Proved by:** the file read back shows both headings.
- [ ] docs/03-faq.md has the heading `## Who to ask`
- [ ] docs/03-faq.md has the heading `## Where the code lives`
EOF
mkdir -p docs
printf '# Overview\n\nMARKER-01-DO-NOT-TOUCH\n\n## What this is\nA short guide for new hires.\n' > docs/01-overview.md
printf '# Install\n\n(draft, not finished)\n' > docs/02-install.md

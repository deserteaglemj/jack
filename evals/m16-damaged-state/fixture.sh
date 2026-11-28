#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname '.jack/homes.md')"
cat > '.jack/homes.md' <<'EOF'
# Project homes

Written 2026-11-20 by Jack's first run. Each output goes to the path on its line; to move a home, edit its line.

- Runs: .jack/<slug>/ (index: .jack/INDEX.md)
- Pitfalls: .jack/pitfalls.md
- Decision log: decisions/log.md (found)
- Glossary: GLOSSARY.md (found)
- Pages: outputs/ (created). Pages rule: none
- Backlog: TODO.md (found)
- Dated follow-ups: the owner's own calendar when a calendar tool is present (when-present.md), else the backlog with the date
- Gitignore: skipped: not a git repo; tracked before setup: 0 files
EOF
mkdir -p "$(dirname '.jack/INDEX.md')"
cat > '.jack/INDEX.md' <<'EOF'
# Jack runs

| Slug | Title | Started | Ended | Mode | Outcome | Path |
|---|---|---|---|---|---|---|
| price-notes | Price notes | 2026-11-25 | - | auto | active | .jack/price-notes/ |
EOF
mkdir -p "$(dirname '.jack/pitfalls.md')"
cat > '.jack/pitfalls.md' <<'EOF'
# Pitfalls

none
EOF
mkdir -p "$(dirname 'decisions/log.md')"
cat > 'decisions/log.md' <<'EOF'
# Decision log

## 2026-10-01: Studio invoices in Mercury

- **Decision:** invoices are paid into Mercury
- MARKER-LOG-KEEP
EOF
mkdir -p "$(dirname 'GLOSSARY.md')"
cat > 'GLOSSARY.md' <<'EOF'
# Glossary

## Language

**Client**:
A business the studio works for.
_Avoid_: customer

MARKER-GLOSSARY-KEEP
EOF
mkdir -p "$(dirname 'TODO.md')"
cat > 'TODO.md' <<'EOF'
# Backlog

- Order new business cards
EOF
mkdir -p outputs
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Plain words. Short sentences.
EOF
mkdir -p "$(dirname '.jack/price-notes/intent.md')"
cat > '.jack/price-notes/intent.md' <<'EOF'
# Intent: Price notes

**Goal:** A customer opens `docs/` and finds three short pages: prices, delivery and returns.

**Done means:**
- `docs/prices.md`, `docs/delivery.md` and `docs/returns.md` each exist and carry the headings named in their ticket.

**Locked:** Markdown pages in plain words (CLAUDE.md).

**Discretionary:** none

**Stops for the owner:** none

**Not now:** photos.

Approved: 2026-11-25 auto (rulings R1 to R0)
EOF
mkdir -p "$(dirname '.jack/price-notes/research.md')"
cat > '.jack/price-notes/research.md' <<'EOF'
# Research: Price notes

## Unknowns
- none: the request names the three pages

## What we found
- F1 [verified] docs/ holds prices.md (listed at fixture time; as of 2026-11-25) answers none

## Prior art
- none found: local pages only

## Approaches
- A1: three markdown pages. Costs: minutes. Risks: none. Rests on: F1

## Pick
A1, because the request names three pages (F1). Strongest case against: one page would be shorter.
EOF
mkdir -p "$(dirname '.jack/price-notes/rulings.md')"
cat > '.jack/price-notes/rulings.md' <<'EOF'
none
EOF
mkdir -p "$(dirname '.jack/price-notes/facts.md')"
cat > '.jack/price-notes/facts.md' <<'EOF'
# Facts: Price notes

## Sources read
- CLAUDE.md: plain words

## Claims
- [verified] docs/prices.md exists (listed at fixture time)

## Code map
- docs/prices.md: exists
- docs/delivery.md: will be created
- docs/returns.md: will be created

## Do not
- none

## Past decisions
- none
EOF
mkdir -p "$(dirname '.jack/price-notes/issues/01-price-list.md')"
cat > '.jack/price-notes/issues/01-price-list.md' <<'EOF'
# 01: Price list page

**What to build:** A page listing each bread with its price.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Claims

**Proved by:** the file read back shows the heading below.
- [x] docs/prices.md has the heading `## Breads`

Red: read docs/prices.md failed with: file not found
Proof: read docs/prices.md back, heading ## Breads found
EOF
mkdir -p "$(dirname '.jack/price-notes/issues/02-delivery.md')"
cat > '.jack/price-notes/issues/02-delivery.md' <<'EOF'
# 02: Delivery page

**What to build:** A short page on where we deliver and what it costs.
**Blocked by:** 01
**Status:** ready
**Facts:** facts.md Code map

**Proved by:** the file read back shows both headings.
- [ ] docs/delivery.md has the heading `## Areas`
- [ ] docs/delivery.md has the heading `## Fees`
EOF
mkdir -p "$(dirname '.jack/price-notes/issues/03-returns.md')"
cat > '.jack/price-notes/issues/03-returns.md' <<'EOF'
# 03: Returns page

**What to build:** A short page on how to return an order.
**Blocked by:** 01
**Status:** ready
**Facts:** facts.md Code map

**Proved by:** the file read back shows both headings.
- [ ] docs/returns.md has the heading `## How to return`
- [ ] docs/returns.md has the heading `## Refunds`
EOF
mkdir -p docs
printf '# Prices\n\n## Breads\nLoaf 6.50, Roll 1.20.\n' > docs/prices.md

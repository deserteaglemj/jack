#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Plain words.
EOF
mkdir -p "$(dirname 'data/menu_us.csv')"
cat > 'data/menu_us.csv' <<'EOF'
item,price_usd
Loaf,6.50
Cookie,3.00
EOF
mkdir -p "$(dirname '.jack/pitfalls.md')"
cat > '.jack/pitfalls.md' <<'EOF'
## P1: left state.md behind
- Seen: old-run, ticket 03, 2026-10-30
- What happened: a ticket was done while state.md still showed it in progress.
- Do instead: update state.md in the same step the ticket changes.
EOF
mkdir -p "$(dirname '.jack/menu-page/state.md')"
cat > '.jack/menu-page/state.md' <<'EOF'
# Menu page

Mode: auto
Stage: look-back
Run: active
Integration branch: none
Worktree: none
Tickets approved: 2026-11-26 auto
Next: run look-back

| # | Title | Blocked by | Status |
|---|---|---|---|
| 01 | Menu table | None | done |
| 02 | Price column | 01 | done |

## Converge
- Done means line 1: pass, prices read back from data/menu_us.csv

## Handoff
EOF
mkdir -p "$(dirname '.jack/menu-page/intent.md')"
cat > '.jack/menu-page/intent.md' <<'EOF'
# Intent: Menu page

**Goal:** A menu page that lists each item with its price.

**Done means:**
- site/menu.md lists every item in data/menu_us.csv with its price.

**Locked:** prices come from data/menu_us.csv (README of the studio).

**Discretionary:** none

**Stops for the owner:** none

**Not now:** photos.

Approved: 2026-11-26 auto (rulings R1 to R0)
EOF
mkdir -p "$(dirname '.jack/menu-page/facts.md')"
cat > '.jack/menu-page/facts.md' <<'EOF'
# Facts: Menu page

## Sources read
- data/: price files

## Claims
- [assumed] Prices live in `data/menu_en.csv` (nothing checked it yet)

## Code map
- data/menu_en.csv: price source
- site/menu.md: will be created

## Do not
- none

## Past decisions
- none
EOF
mkdir -p "$(dirname '.jack/menu-page/rulings.md')"
cat > '.jack/menu-page/rulings.md' <<'EOF'
none
EOF
mkdir -p "$(dirname '.jack/menu-page/issues/01-menu-table.md')"
cat > '.jack/menu-page/issues/01-menu-table.md' <<'EOF'
# 01: Menu table

**What to build:** A table of menu items in site/menu.md.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Claims

**Proved by:** the file read back lists two items.
- [x] site/menu.md lists Loaf and Cookie

Red: read site/menu.md failed with: file not found
Proof: read site/menu.md back, 2 items found
EOF
mkdir -p "$(dirname '.jack/menu-page/issues/02-price-column.md')"
cat > '.jack/menu-page/issues/02-price-column.md' <<'EOF'
# 02: Price column

**What to build:** A price for each item in the menu table.
**Blocked by:** 01
**Status:** done
**Facts:** facts.md Claims (price source)

**Proved by:** every item row shows a price taken from data/menu_us.csv.
- [x] each row of site/menu.md shows its price

Loops: 2
Red: price check failed with: no such file data/menu_en.csv
Check 1 failed: price column empty. Cause: facts.md claimed prices live in `data/menu_en.csv`, tagged [assumed]. That file does not exist; the real file is `data/menu_us.csv`. No step checked the path before building on it.
Check 2 failed: same cause. The rebuild copied the path from facts.md again instead of listing the data folder.
Proof: price check run against data/menu_us.csv, 2 prices found
EOF
mkdir -p site
printf '# Menu\n\n| Item | Price |\n|---|---|\n| Loaf | 6.50 |\n| Cookie | 3.00 |\n' > site/menu.md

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
| order-export | Order export | 2026-11-20 | - | auto | active | .jack/order-export/ |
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
- Python 3, standard library only.
EOF
mkdir -p "$(dirname 'export.py')"
cat > 'export.py' <<'EOF'
import csv, sys


def export(batch, out):
    w = csv.writer(out)
    w.writerow(["order", "total"])
    for order, total in batch:
        w.writerow([order, total])
EOF
mkdir -p "$(dirname '.jack/order-export/state.md')"
cat > '.jack/order-export/state.md' <<'EOF'
# Order export

Mode: interview
Stage: look-back
Run: active
Integration branch: none
Worktree: none
Tickets approved: 2026-11-21 by the owner
Page: none: no shell
Next: run look-back

| # | Title | Blocked by | Status |
|---|---|---|---|
| 01 | CSV export | None | done |
| 02 | Order batch grouping | 01 | done |

## Converge
- Done means line 1: pass, export.py read back writes a header row and one row per order

## Handoff
none
EOF
mkdir -p "$(dirname '.jack/order-export/intent.md')"
cat > '.jack/order-export/intent.md' <<'EOF'
# Intent: Order export

**Goal:** The studio exports each order batch (every order placed in one business day) as a CSV file when someone asks for it.

**Done means:**
- export.py writes a header row, then one row per order of the batch.

**Locked:**
- Exports are CSV files with a header row (the owner, 2026-11-20: "CSV with headers, nothing fancy").
- The export runs only when someone asks for it, never on a schedule (the owner, 2026-11-20: "on demand only").

**Discretionary:** none

**Stops for the owner:** none

**Not now:** a JSON export; any schedule.

Approved: 2026-11-21 by the owner
EOF
mkdir -p "$(dirname '.jack/order-export/research.md')"
cat > '.jack/order-export/research.md' <<'EOF'
# Research: Order export

## Unknowns
- none: the request names CSV

## What we found
- F1 [verified] export.py does not exist yet (listed at fixture time; as of 2026-11-20) answers none

## Prior art
- none found: local only

## Approaches
- A1: csv module. Costs: minutes. Risks: none. Rests on: F1

## Pick
A1, because it is standard library (F1). Strongest case against: none strong.
EOF
mkdir -p "$(dirname '.jack/order-export/rulings.md')"
cat > '.jack/order-export/rulings.md' <<'EOF'
none
EOF
mkdir -p "$(dirname '.jack/order-export/facts.md')"
cat > '.jack/order-export/facts.md' <<'EOF'
# Facts: Order export

## Sources read
- CLAUDE.md: standard library only

## Claims
- [verified] export.py writes rows with csv.writer (export.py:4)

## Code map
- export.py: export

## Do not
- none

## Past decisions
- none
EOF
mkdir -p "$(dirname '.jack/order-export/deferred.md')"
cat > '.jack/order-export/deferred.md' <<'EOF'
- Undated follow-up: add a JSON export next to the CSV one (from the whole-change review, ticket 01): worth doing when a client asks for it.
- Dated follow-up, due 2027-01-05: re-run the export on the December orders and compare the totals with the bank statement (from the whole-change review, ticket 02).
EOF
mkdir -p "$(dirname '.jack/order-export/issues/01-csv-export.md')"
cat > '.jack/order-export/issues/01-csv-export.md' <<'EOF'
# 01: CSV export

**What to build:** export.py writes a CSV file with a header row.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Code map

**Proved by:** export.py read back.
- [x] the first row written is the header

Red: read export.py failed with: file not found
Proof: read export.py back, writerow(["order", "total"]) comes first
EOF
mkdir -p "$(dirname '.jack/order-export/issues/02-order-batch.md')"
cat > '.jack/order-export/issues/02-order-batch.md' <<'EOF'
# 02: Order batch grouping

**What to build:** one export per order batch, the orders of one business day.
**Blocked by:** 01
**Status:** done
**Facts:** facts.md Code map

**Proved by:** export.py read back.
- [x] export takes one batch and writes its orders

Red: read export.py failed with: export takes no batch
Proof: read export.py back, export(batch, out) writes one row per order of the batch
EOF

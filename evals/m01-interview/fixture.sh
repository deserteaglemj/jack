#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Harbor Reports

Harbor Reports is a small Python script, `report.py`, that reads `data/weekly.csv` and prints a weekly sales summary in the terminal. The studio team runs it by hand every Monday.

Clients ask for the report too. Today we copy the output into an email.

## Files
- report.py: the script
- data/weekly.csv: one row per sale (date, item, amount)
EOF
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Python 3, standard library only.
- Keep each script under 200 lines.
EOF
mkdir -p "$(dirname 'report.py')"
cat > 'report.py' <<'EOF'
import csv
from collections import defaultdict

totals = defaultdict(float)
with open("data/weekly.csv") as f:
    for row in csv.DictReader(f):
        totals[row["item"]] += float(row["amount"])
for item, amount in sorted(totals.items()):
    print(f"{item}: {amount:.2f}")
EOF
mkdir -p "$(dirname 'data/weekly.csv')"
cat > 'data/weekly.csv' <<'EOF'
date,item,amount
2026-11-16,Loaf,6.50
2026-11-16,Cookie,3.00
2026-11-17,Loaf,6.50
EOF

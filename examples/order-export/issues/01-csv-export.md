# 01: CSV export

**What to build:** export.py writes a CSV file with a header row.
**Blocked by:** None
**Status:** done
**Facts:** facts.md Code map

**Proved by:** export.py read back.
- [x] the first row written is the header

Red: read export.py failed with: file not found
Proof: read export.py back, writerow(["order", "total"]) comes first

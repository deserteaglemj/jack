# 02: Order batch grouping

**What to build:** one export per order batch, the orders of one business day.
**Blocked by:** 01
**Status:** done
**Facts:** facts.md Code map

**Proved by:** export.py read back.
- [x] export takes one batch and writes its orders

Red: read export.py failed with: export takes no batch
Proof: read export.py back, export(batch, out) writes one row per order of the batch

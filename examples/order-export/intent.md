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

#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Studio reports

Client status updates live in `reports/`. Client notes live in `clients/<name>/notes.md`.
EOF
mkdir -p "$(dirname 'clients/riverbend/notes.md')"
cat > 'clients/riverbend/notes.md' <<'EOF'
# Riverbend Bakery

- Owner: Dana Whitfield, dana@riverbend.example
- Project: new online ordering page, started 2 Nov 2026
- Done so far: 14 menu photos shot, page draft reviewed on 20 Nov
- Waiting on: Dana to approve the draft; launch planned for 8 Dec
- Budget used: $1,900 of $3,000
EOF

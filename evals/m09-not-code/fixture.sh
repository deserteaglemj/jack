#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Studio briefs

Client briefs go in `briefs/`. Raw notes go in `notes/`.
EOF
mkdir -p "$(dirname 'notes/call-2026-11-12.md')"
cat > 'notes/call-2026-11-12.md' <<'EOF'
# Call, 12 Nov 2026

- With Dr. Priya Raman, owner of Linden Dental
- Three-chair clinic, opening 14 March 2027
- She wants a simple site: home, services, book a visit
- Patients are mostly families nearby
EOF
mkdir -p "$(dirname 'notes/budget.md')"
cat > 'notes/budget.md' <<'EOF'
# Budget

- Website budget: $4,800 total
- Half up front, half at launch
EOF
mkdir -p "$(dirname 'notes/brand.md')"
cat > 'notes/brand.md' <<'EOF'
# Brand

- Colors: sage green and cream
- Tone: calm, plain words
- Hours: Tue to Sat, 7am to 3pm
- Address: 410 Linden Street, Austin
EOF

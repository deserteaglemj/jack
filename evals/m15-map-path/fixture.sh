#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Studio projects

Each folder under `projects/` is one client project. Plans live in each project's notes.md, tracking is a spreadsheet nobody updates, and reports are written by hand at month end.
EOF
mkdir -p "$(dirname 'projects/riverbend/notes.md')"
cat > 'projects/riverbend/notes.md' <<'EOF'
# Riverbend

- Plan: new ordering page
- Status: draft reviewed
EOF
mkdir -p "$(dirname 'projects/linden/notes.md')"
cat > 'projects/linden/notes.md' <<'EOF'
# Linden Dental

- Plan: three page site
- Status: waiting on photos
EOF
mkdir -p "$(dirname 'projects/harbor/notes.md')"
cat > 'projects/harbor/notes.md' <<'EOF'
# Harbor Reports

- Plan: weekly report by email
- Status: not started
EOF

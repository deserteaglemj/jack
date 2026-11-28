#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
git init -q
git config user.email "fixture@example.invalid"
git config user.name "fixture"
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Plant log

Notes on the plants in the studio.
EOF
mkdir -p "$(dirname 'decisions/log.md')"
cat > 'decisions/log.md' <<'EOF'
# Decision log

## 2026-10-01: Keep plant notes in markdown

- **Decision:** one markdown file per plant
- **Why:** easy to read on a phone
- MARKER-LOG-KEEP
EOF
mkdir -p "$(dirname 'GLOSSARY.md')"
cat > 'GLOSSARY.md' <<'EOF'
# Glossary

## Language

**Cutting**:
A piece of a plant set in water to root.
_Avoid_: clipping

MARKER-GLOSSARY-KEEP
EOF
git add -A
git commit -q -m "Initial fixture"

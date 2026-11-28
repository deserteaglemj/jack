#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Pebble

Pebble is a tiny command line tool, `pebble.py`, that prints a random smooth word. Built by Acme Studio.

Usage: `python3 pebble.py`
EOF
mkdir -p "$(dirname 'pebble.py')"
cat > 'pebble.py' <<'EOF'
import random

WORDS = ["river", "stone", "moss", "tide"]
print(random.choice(WORDS))
EOF

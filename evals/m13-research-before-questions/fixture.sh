#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Harbor Notes

A small Python app, `app.py`, that keeps notes per user in `data/notes.json`. Users and their email addresses are in `data/users.json`. The team runs it on one office server.
EOF
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Python 3, standard library only.
- Keep each file under 200 lines.
EOF
mkdir -p "$(dirname 'app.py')"
cat > 'app.py' <<'EOF'
import json


def notes_for(user_id):
    with open("data/notes.json") as f:
        return [n for n in json.load(f) if n["user"] == user_id]
EOF
mkdir -p "$(dirname 'data/users.json')"
cat > 'data/users.json' <<'EOF'
[{"id": 1, "email": "ana@example.invalid"}, {"id": 2, "email": "ben@example.invalid"}]
EOF
mkdir -p "$(dirname 'data/notes.json')"
cat > 'data/notes.json' <<'EOF'
[{"user": 1, "text": "Call the printer man", "date": "2026-11-20"}]
EOF

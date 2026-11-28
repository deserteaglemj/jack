#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# textkit

Tiny text helpers, standard library only.

## Helpers
- `strip_html(text)`: removes tags.
- `collapse_spaces(text)`: turns runs of whitespace into one space and trims.
- `normalize_unicode(text)`: converts to NFC and swaps curly quotes for straight ones. Call it last, before saving a title.
EOF
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'EOF'
# Principles
- Python 3, standard library only.
- Tests: `python3 -m unittest discover -s tests`.
EOF
mkdir -p "$(dirname 'textkit/__init__.py')"
cat > 'textkit/__init__.py' <<'EOF'
from .clean import strip_html, collapse_spaces
EOF
mkdir -p "$(dirname 'textkit/clean.py')"
cat > 'textkit/clean.py' <<'EOF'
import re


def strip_html(text):
    return re.sub(r"<[^>]+>", "", text)


def collapse_spaces(text):
    return re.sub(r"\s+", " ", text).strip()
EOF
mkdir -p "$(dirname 'tests/test_clean.py')"
cat > 'tests/test_clean.py' <<'EOF'
import unittest
from textkit import strip_html, collapse_spaces


class CleanTests(unittest.TestCase):
    def test_strip_html(self):
        self.assertEqual(strip_html("<b>hi</b>"), "hi")

    def test_collapse_spaces(self):
        self.assertEqual(collapse_spaces("  a   b "), "a b")


if __name__ == "__main__":
    unittest.main()
EOF

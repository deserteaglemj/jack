#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
cat > 'README.md' <<'EON'
# Field notes

My own notes on plants I grow. Not shared with anyone.
EON
cat > 'tomatoes.md' <<'EON'
# Tomatoes

- Sown 2 March, potted on 20 March
- Water every second day once they flower
EON

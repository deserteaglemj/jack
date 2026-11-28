#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
mkdir -p "$(dirname 'README.md')"
cat > 'README.md' <<'EOF'
# Lantern

Lantern is a tiny Node.js command line tool, `lantern.js`, that prints the time in three cities.
Run it with `node lantern.js`.
EOF
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'EOF'
{
  "name": "lantern",
  "version": "1.0.0",
  "bin": "lantern.js"
}
EOF
mkdir -p "$(dirname 'lantern.js')"
cat > 'lantern.js' <<'EOF'
for (const tz of ["Europe/London", "America/Chicago", "Asia/Tokyo"]) {
  console.log(tz, new Date().toLocaleTimeString("en-GB", { timeZone: tz }));
}
EOF

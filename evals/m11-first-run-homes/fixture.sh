#!/usr/bin/env bash
# Runs in the empty workspace before Claude starts (only with --scaffold).
set -euo pipefail
git init -q
git config user.email "fixture@example.invalid"
git config user.name "fixture"

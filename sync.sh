#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
git pull --rebase --autostash origin main || true
if [[ -n "$(git status --porcelain)" ]]; then
  git add -A
  git commit -m "Auto-sync notes: $(date +%Y-%m-%d_%H:%M)"
  git push origin main
fi

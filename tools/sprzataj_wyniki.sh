#!/usr/bin/env bash
# Usuwa TYLKO jednorazowe przebiegi testowe, zostawiając wynik referencyjny.
# Uruchom: tools/sprzataj_wyniki.sh [--dry-run]
set -euo pipefail
cd "$(dirname "$0")/.."

KEEP=("bench-20261110-final.json" "raport-final.md" "szczegoly-final.md" "szczegoly-final.csv"
      "latest.json" "latest.md" "latest-szczegoly.md" "latest-szczegoly.csv")
DRY=""; [[ "${1:-}" == "--dry-run" ]] && DRY=1

shopt -s nullglob
for f in results/bench-*.json results/raport-*.md results/szczegoly-*.md results/szczegoly-*.csv; do
    base=$(basename "$f")
    skip=0
    for k in "${KEEP[@]}"; do [[ "$base" == "$k" ]] && skip=1 && break; done
    if [[ $skip -eq 0 ]]; then
        [[ -n "$DRY" ]] && echo "usunąłbym: $f" || { echo "usuwam: $f"; rm -f "$f"; }
    fi
done
echo "Zachowane: ${KEEP[*]}"

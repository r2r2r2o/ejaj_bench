#!/usr/bin/env bash
# Kopia wyniku finalnego poza katalogiem results/ (do .backup/).
#
# Powód: `rm results/bench-2026*` przy sprzątaniu przebiegów testowych kasował
# też plik finalny, bo glob pasował i do niego. Zdarzyło się DWUKROTNIE.
# Kopia w .backup/ jest poza zasięgiem takich sprzątań.
#
# Użycie:
#   bash tools/backup_wynikow.sh           # kopia
#   bash tools/backup_wynikow.sh restore   # przywrócenie z .backup/
set -euo pipefail
cd "$(dirname "$0")/.."

PLIKI="bench-20261110-final.json raport-final.md szczegoly-final.md szczegoly-final.csv"

if [ "${1:-}" = "restore" ]; then
  for f in $PLIKI; do
    [ -f ".backup/$f" ] && cp ".backup/$f" "results/$f" && echo "przywrocono: $f"
  done
  cp results/bench-20261110-final.json results/latest.json 2>/dev/null || true
  cp results/raport-final.md results/latest.md 2>/dev/null || true
  echo "OK — latest.* wskazuje na wynik finalny"
  exit 0
fi

mkdir -p .backup
for f in $PLIKI; do
  [ -f "results/$f" ] && cp "results/$f" ".backup/$f"
done
echo "Kopia w .backup/: $(ls -1 .backup/ | tr '\n' ' ')"

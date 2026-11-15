#!/usr/bin/env bash
# Pelny przebieg: sprawdzenie serwerow + wydajnosc + jakosc + mini-SWE.
# Uzycie:
#   ./run_all.sh                       # wszystko, wszystkie modele z models.yaml
#   ./run_all.sh qwen2.5-7b-q4         # tylko wybrany model
#   LAYERS="quality swe" ./run_all.sh  # tylko wybrane warstwy
set -euo pipefail

cd "$(dirname "$0")"

LAYERS="${LAYERS:-speed quality swe}"
SPEED_RUNS="${SPEED_RUNS:-5}"

echo "== 1/3 Sprawdzam serwery (doctor) =="
if ! python3 -m localbench doctor "$@"; then
  echo
  echo "Popraw konfiguracje w models.yaml / uruchom llama-server i sprobuj ponownie."
  echo "Mozesz tez pominac test i uruchomic: python3 -m localbench run ..."
  exit 1
fi

echo
echo "== 2/3 Benchmark (warstwy: $LAYERS) =="
# shellcheck disable=SC2086
python3 -m localbench run --layers $LAYERS --speed-runs "$SPEED_RUNS" "$@"

echo
echo "== 3/3 Gotowe =="
echo "Raport Markdown: results/latest.md"
echo "Pelne dane JSON: results/latest.json"

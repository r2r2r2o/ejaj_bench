#!/usr/bin/env bash
# Demo offline: uruchamia 3 mock-serwery i robi pelny przebieg benchmarku.
# Sluzy do sprawdzenia dzialania harnessu i podejrzenia raportu bez pobierania modeli.
#
#   ./tools/demo_offline.sh              # pelny przebieg na mockach
#   ./tools/demo_offline.sh --layers quality
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-python3}"
if ! "$PY" -c 'import sys; sys.exit(sys.version_info < (3, 13))' >/dev/null 2>&1; then
  if [ -z "${PYTHON:-}" ] && python3.13 -c 'import sys; sys.exit(sys.version_info < (3, 13))' >/dev/null 2>&1; then
    PY=python3.13
  else
    echo "BLAD: wymagany Python 3.13 lub nowszy (ustaw PYTHON na jego sciezke)." >&2
    exit 1
  fi
fi

PIDS=()
cleanup() {
  for pid in "${PIDS[@]:-}"; do
    kill "$pid" 2>/dev/null || true
  done
}
trap cleanup EXIT

echo "== Startuje mock-serwery =="
"$PY" tools/mock_llama.py --port 18080 --name mock-szybki-duzy --skill 0.88 --decode-tps 210 --prefill-tps 1400 &
PIDS+=($!)
"$PY" tools/mock_llama.py --port 18081 --name mock-sredni --skill 0.72 --decode-tps 95 --prefill-tps 620 &
PIDS+=($!)
"$PY" tools/mock_llama.py --port 18082 --name mock-maly-szybki --skill 0.45 --decode-tps 330 --prefill-tps 900 &
PIDS+=($!)

for port in 18080 18081 18082; do
  for _ in $(seq 1 50); do
    if curl -sf "http://127.0.0.1:${port}/health" >/dev/null 2>&1; then break; fi
    sleep 0.1
  done
done
echo "   gotowe"

cat > models.demo.yaml <<'EOF'
# Plik wygenerowany przez tools/demo_offline.sh
models:
  - name: mock-szybki-duzy
    base_url: http://127.0.0.1:18080
    source: "MOCK (demo) - skill 0.88, ~210 tok/s"
  - name: mock-sredni
    base_url: http://127.0.0.1:18081
    source: "MOCK (demo) - skill 0.72, ~95 tok/s"
  - name: mock-maly-szybki
    base_url: http://127.0.0.1:18082
    source: "MOCK (demo) - skill 0.45, ~330 tok/s"
EOF

echo "== Benchmark =="
"$PY" -m localbench run --models-file models.demo.yaml --output results-demo \
  --speed-runs 3 "$@"

echo
echo "Raport demo: results-demo/latest.md"

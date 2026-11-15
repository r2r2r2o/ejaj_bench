#!/usr/bin/env bash
# Pobiera lokalne toolchainy dla zadań Kotlin i PostgreSQL (Linux/macOS).
# Uruchom raz w katalogu głównym projektu: bash tools/pobierz_toolchainy.sh
set -euo pipefail
cd "$(dirname "$0")/.."

echo "[1/2] Kotlin compiler 2.0.21 ..."
if [ -x tools/kotlinc/bin/kotlinc ]; then
  echo "    już jest — pomijam"
else
  tmp="$(mktemp -d)"
  curl -sL -o "$tmp/kotlin.zip" \
    "https://github.com/JetBrains/kotlin/releases/download/v2.0.21/kotlin-compiler-2.0.21.zip"
  unzip -q -o "$tmp/kotlin.zip" -d tools/
  rm -rf "$tmp"
fi

echo "[2/2] PostgreSQL przez PGlite (WASM) ..."
if ! command -v node >/dev/null 2>&1; then
  echo "    BRAK Node.js — zadania PostgreSQL będą pomijane (nie zerowane)."
  exit 0
fi
if [ -d tools/pg/node_modules/@electric-sql/pglite ]; then
  echo "    już jest — pomijam"
else
  (cd tools/pg && npm install --no-audit --no-fund)
fi

echo
echo "Gotowe. Sprawdź: python3 -m localbench doctor"

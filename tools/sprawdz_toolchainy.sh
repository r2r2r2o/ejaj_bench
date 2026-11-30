#!/usr/bin/env bash
# Sprawdza i naprawia lokalne toolchainy (Kotlin, PostgreSQL/PGlite).
# Katalogi node_modules i bity +x nie zawsze przeżywają kopiowanie/snapshot —
# ten skrypt doprowadza je do stanu używalności. Uruchom po sklonowaniu/przeniesieniu.
set -uo pipefail
cd "$(dirname "$0")/.."

ok=0; fail=0

echo "[1/2] Kotlin ..."
if [ -f tools/kotlinc/bin/kotlinc ]; then
  chmod +x tools/kotlinc/bin/kotlinc 2>/dev/null
  # Prywatny katalog zapobiega kolizji i podmianie przewidywalnych /tmp/_lb_k.*.
  # Gdy mktemp się nie powiedzie, nie próbujemy użyć współdzielonego fallbacku.
  if kt_tmp=$(mktemp -d "${TMPDIR:-/tmp}/lb-kotlin.XXXXXXXX"); then
    trap 'rm -rf -- "$kt_tmp"' EXIT
    if printf 'fun main(){println(1)}\n' > "$kt_tmp/probe.kt" &&
       tools/kotlinc/bin/kotlinc "$kt_tmp/probe.kt" -include-runtime -d "$kt_tmp/probe.jar" -nowarn >/dev/null 2>&1 &&
       java -jar "$kt_tmp/probe.jar" >/dev/null 2>&1; then
      echo "    OK - kompiluje i uruchamia"
      ok=$((ok+1))
    else
      echo "    BŁĄD - plik jest, ale nie kompiluje (uruchom tools/pobierz_toolchainy.sh)"
      fail=$((fail+1))
    fi
  else
    echo "    BŁĄD - nie można utworzyć prywatnego katalogu tymczasowego"
    fail=$((fail+1))
  fi
else
  echo "    brak - uruchom tools/pobierz_toolchainy.sh (zadania Kotlin będą pomijane)"
fi

echo "[2/2] PostgreSQL (PGlite) ..."
if ! command -v node >/dev/null 2>&1; then
  echo "    brak Node.js - zadania PostgreSQL będą pomijane"
elif [ ! -d tools/pg/node_modules/@electric-sql/pglite ]; then
  echo "    brak paczki - instaluję (npm install)..."
  (cd tools/pg && npm install --no-audit --no-fund >/dev/null 2>&1) || true
fi
if [ -d tools/pg/node_modules/@electric-sql/pglite ] &&
   echo '{"query":"select 1 as x"}' | node tools/pg/run_sql.mjs 2>/dev/null | grep -q '"ok":true'; then
  echo "    OK - prawdziwy PostgreSQL odpowiada"
  ok=$((ok+1))
else
  echo "    BŁĄD - PGlite nie odpowiada"
  fail=$((fail+1))
fi

echo
echo "Sprawdzone: OK=$ok, błędy=$fail"
[ "$fail" -eq 0 ] || echo "Uwaga: brakujące narzędzia powodują POMINIĘCIE zadań, nie zerowanie."
exit 0

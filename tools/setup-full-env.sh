#!/bin/bash
# Odtworzenie pełnego środowiska testowego (dobicie 2026-11-25).
#
# Suita bazowa: 4605P/92S/1X. Po tym skrypcie: -67 skipów (dotnet 54,
# pwsh 7, AWS CLI 6, postgres 12+1 autovacuum). Zostają celowe (23) i wine (1).
# UWAGA: /home/user/.cache i /tmp NIE persistują w snapshotach — po nowej
# sesji sandboxa skrypt trzeba puścić ponownie. Idempotentny.
set -euo pipefail

CACHE=/home/user/.cache
export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1 DOTNET_NOLOGO=1

# --- .NET SDK 8 + 10 (testy celują w net10.0; część wymaga SDK w PATH) ---
if [ ! -x "$CACHE/dotnet/dotnet" ]; then
  mkdir -p "$CACHE/dotnet"
  curl -sL --max-time 900 -o /tmp/sdk8.tar.gz \
    https://builds.dotnet.microsoft.com/dotnet/Sdk/8.0.404/dotnet-sdk-8.0.404-linux-x64.tar.gz
  tar xzf /tmp/sdk8.tar.gz -C "$CACHE/dotnet" && rm /tmp/sdk8.tar.gz
fi
if [ ! -d "$CACHE/dotnet/sdk/10.0.404" ]; then
  curl -sL --max-time 900 -o /tmp/sdk10.tar.gz \
    https://builds.dotnet.microsoft.com/dotnet/Sdk/10.0.404/dotnet-sdk-10.0.404-linux-x64.tar.gz
  tar xzf /tmp/sdk10.tar.gz -C "$CACHE/dotnet" && rm /tmp/sdk10.tar.gz
fi
# Bez tego katalogu `dotnet build` WISI (TMPDIR z testów musi istnieć).
mkdir -p "$CACHE/dotnet-tmp"

# --- PowerShell (testy: PWSH albo PATH albo ten fallback) ---
if [ ! -x "$CACHE/pwsh-local/unpacked/pwsh" ]; then
  mkdir -p "$CACHE/pwsh-local/unpacked"
  URL=$(curl -s --max-time 30 https://api.github.com/repos/PowerShell/PowerShell/releases/latest \
    | grep -o 'https://[^"]*linux-x64.tar.gz' | head -1)
  curl -sL --max-time 600 -o /tmp/pwsh.tar.gz "$URL"
  tar xzf /tmp/pwsh.tar.gz -C "$CACHE/pwsh-local/unpacked" && rm /tmp/pwsh.tar.gz
fi

# --- AWS CLI v1 + psycopg (pip; testy AWS: twarda ścieżka /tmp/awscheck) ---
pip install --quiet awscli "psycopg[binary]"
mkdir -p /tmp/awscheck/bin
ln -sf "$(command -v aws)" /tmp/awscheck/bin/aws

# --- PostgreSQL 18 (binaria zonky; test szuka ich przez pg_config --bindir) ---
if [ ! -x "$CACHE/pg18/bin/initdb" ]; then
  mkdir -p "$CACHE/pg18"
  curl -sL --max-time 900 -o /tmp/pg18.jar \
    "https://repo1.maven.org/maven2/io/zonky/test/postgres/embedded-postgres-binaries-linux-amd64/18.7.0/embedded-postgres-binaries-linux-amd64-18.7.0.jar"
  (cd "$CACHE/pg18" && unzip -q -o /tmp/pg18.jar && rm /tmp/pg18.jar \
    && tar xf postgres-linux-x86_64.txz && rm postgres-linux-x86_64.txz)
fi
mkdir -p "$CACHE/pgshim"
printf '#!/bin/sh\nif [ "$1" = "--bindir" ]; then echo %s/bin; else exec /usr/bin/pg_config "$@"; fi\n' \
  "$CACHE/pg18" > "$CACHE/pgshim/pg_config"
chmod +x "$CACHE/pgshim/pg_config"

echo "OK. Uruchamianie suity:"
echo "  PATH=/tmp/kt/kotlinc/bin:$CACHE/dotnet:$CACHE/pwsh-local/unpacked:$CACHE/pgshim:\$PATH \\"
echo "    RUN_PG_AUTOVACUUM_TESTS=1 python3 -m pytest tests/ -p no:cacheprovider -q"

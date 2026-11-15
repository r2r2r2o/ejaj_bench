#!/usr/bin/env bash
# Przykladowe uruchomienie llama-server dla kilku modeli (CPU).
# Dostosuj sciezki do GGUF, liczbe watkow i kontekst. Kazdy model na innym porcie,
# zeby localbench mogl je porownac w jednym przebiegu.
#
# Uwaga: na CPU liczba watkow = liczba rdzeni fizycznych (nie logicznych) bywa najszybsza.
# Sprawdz `lscpu | grep -E "Core|Socket|Thread"`.
set -euo pipefail

LLAMA_SERVER="${LLAMA_SERVER:-llama-server}"     # albo pelna sciezka do binarki
THREADS="${THREADS:-8}"
CTX="${CTX:-8192}"
MODELS_DIR="${MODELS_DIR:-./models}"

run() {  # name_file port
  local file="$1" port="$2"
  echo "==> $file na porcie $port"
  "$LLAMA_SERVER" \
    -m "$MODELS_DIR/$file" \
    -c "$CTX" \
    -t "$THREADS" \
    --host 127.0.0.1 --port "$port" \
    --metrics \
    -fa \
    "$@"
}

# Uruchamiaj pojedynczo (Ctrl+C konczy dany serwer) albo w osobnych terminalach / tmux.
# Przyklady — podmnien nazwy plikow na swoje:
case "${1:-all}" in
  qwen)   run "qwen2.5-7b-instruct-q4_k_m.gguf" 8080 ;;
  llama)  run "Llama-3.1-8B-Instruct-Q4_K_M.gguf" 8081 ;;
  gemma)  run "gemma-3-4b-it-Q4_K_M.gguf" 8082 ;;
  all)
    cat <<'EOF'
Uruchom konkretny model, np.:
  ./servers.example.sh qwen
  ./servers.example.sh llama
albo odpal kazdy w osobnym terminalu (tmux) i wtedy `python -m localbench run`.
EOF
    ;;
esac

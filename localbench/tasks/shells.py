"""Bash, zsh, PowerShell, cmd.exe, obsługa CLI + realne wykonanie skryptów bash w sandboxie."""
from __future__ import annotations

import os
import re
import subprocess
import tempfile

from . import Task, any_group, matches, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


# ---------------------------------------------------------------- BASH (realne)
BASH_DATA = {
    "logs/app.log": (
        "2026-01-01 INFO  start\n"
        "2026-01-01 ERROR db timeout host=db1\n"
        "2026-01-02 INFO  ok\n"
        "2026-01-02 ERROR db timeout host=db2\n"
        "2026-01-03 WARN  slow\n"
        "2026-01-03 ERROR cache miss host=db1\n"
    ),
    "logs/extra.log": "2026-01-04 ERROR disk full\n",
}

BASH_HARNESS = """
cd "$WORKDIR"
if [ -f solution.sh ]; then
  bash solution.sh > out.txt 2> err.txt
  echo "EXIT=$?"
  echo '--- OUT ---'
  cat out.txt
  echo '--- ERR ---'
  head -5 err.txt
else
  echo "EXIT=127"
  echo "brak pliku solution.sh"
fi
"""


def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from ..sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)


def _bash_evaluator(data_files: dict[str, str], checks: list[tuple[str, str]]):
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        script = _extract_script(text)
        if not script.strip():
            return 0.0, "brak skryptu bash w odpowiedzi"
        # Warunki typu „nie używa ls|wc" są PRAWDZIWE o dowolnym tekście, więc samo
        # „42" zbierało 0,17–0,20 punktu. Odpowiedź musi wyglądać na polecenie:
        # musi zawierać choć jedno słowo-polecenie powłoki.
        if not re.search(r"\b(set|if|then|for|while|do|done|fi|echo|exit|cd|printf|"
                         r"cat|grep|sed|awk|find|xargs|sort|head|tail|mv|cp|rm|mkdir|"
                         r"ls|wc|local|trap|function)\b", script):
            return 0.0, f"to nie jest skrypt bash: {script.strip()[:60]!r}"
        return _run_bash(script, data_files, checks)

    _ev.requires_exec = True  # type: ignore[attr-defined]   # (#90) jedna polityka
    return _ev


def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body


# --------------------------------------------------------------- PowerShell / cmd
def _ps_evaluator(required: list[str], forbidden: list[str] | None = None):
    req = [re.compile(p, re.I | re.S) for p in required]
    forb = [re.compile(p, re.I | re.S) for p in (forbidden or [])]

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if not body.strip():
            return 0.0, "pusta odpowiedź"
        missing = [rx.pattern for rx in req if not rx.search(body)]
        bad = [rx.pattern for rx in forb if rx.search(body)]
        # Kryterium „nie używa X" jest PRAWDZIWE o dowolnym tekście, więc sam brak
        # zakazanego wzorca nagradzał odpowiedzi bez treści („42" dostawało 0,20,
        # mimo że żadnego wymagania nie spełniało). Punkty za zakazane wzorce
        # przyznajemy TYLKO proporcjonalnie do spełnionych wymagań.
        total = len(req) + len(forb)
        trafione_req = len(req) - len(missing)
        if req and trafione_req == 0:
            return 0.0, ("brak: " + "; ".join(m[:36] for m in missing))
        got = trafione_req + (len(forb) - len(bad))
        return (got / total if total else 0.0), (
            ("ok" if not missing and not bad else "")
            + ("; brak: " + "; ".join(m[:36] for m in missing) if missing else "")
            + ("; niedozwolone: " + "; ".join(b[:36] for b in bad) if bad else "")
        )

    return _ev


_T += [
    # ------------------------------------------------------------- BASH
    Task(
        key="bash-logi-bledow", domain="bash", difficulty=2, lang="pl",
        title="Bash: zliczanie błędów z logów",
        prompt=(
            "W katalogu `logs/` są pliki `.log`. Napisz skrypt bash `solution.sh`, który wypisze liczbę "
            "wystąpień `ERROR` w każdym pliku w formacie `<nazwa_pliku>: <liczba>` (posortowane po nazwie), "
            "a na końcu linię `TOTAL: <suma>`. Skrypt jest uruchamiany w katalogu roboczym z podkatalogiem `logs/`. "
            "Zwróć tylko kod w ```bash."
        ),
        max_tokens=700,
        evaluator=_bash_evaluator(BASH_DATA, [
            ("out_contains", "app.log: 3"),
            ("out_contains", "extra.log: 1"),
            ("out_contains", "TOTAL: 4"),
        ]),
        solution="""set -euo pipefail

total=0
for file in $(ls logs/*.log | sort); do
  count=$(grep -c ERROR "$file" || true)
  echo "$(basename "$file"): $count"
  total=$((total + count))
done
echo "TOTAL: $total"
""",
    ),
    Task(
        key="bash-bezpieczny-skrypt", domain="bash", difficulty=3, lang="pl",
        title="Bash: bezpieczny skrypt (set -euo pipefail)",
        prompt=(
            "Napisz `solution.sh`, który: (1) ma `set -euo pipefail`, (2) przyjmuje ścieżkę katalogu jako "
            "`$1` i kończy się błędem, gdy go brak lub nie istnieje, (3) tworzy plik `raport.txt` z liczbą "
            "plików `.log` w tym katalogu w formacie `PLIKI: <n>`. Skrypt nie może używać `ls | wc -l`. "
            "Zwróć tylko kod w ```bash."
        ),
        max_tokens=800,
        evaluator=lambda text, _r=(""): _bash_safe_script(text),
        solution="""set -euo pipefail

if [ -z "${1:-}" ]; then
  echo "użycie: $0 <katalog>" >&2
  exit 1
fi
if [ ! -d "$1" ]; then
  echo "katalog nie istnieje: $1" >&2
  exit 1
fi

count=$(find "$1" -maxdepth 1 -type f -name '*.log' | wc -l | tr -d ' ')
printf 'PLIKI: %s\n' "$count" > raport.txt
""",
    ),
    Task(
        key="bash-przetwarzanie", domain="bash", difficulty=3, lang="pl",
        title="Bash: agregacja po polach",
        prompt=(
            "Plik `logs/app.log` ma linie `DATA POZIOM komunikat host=X`. Napisz `solution.sh`, który wypisze "
            "liczbę wystąpień każdego `host=` posortowaną malejąco po liczbie, w formacie `<host> <liczba>` "
            "oraz linię `UNIKALNE: <liczba unikalnych hostów>`. Zwróć tylko kod w ```bash."
        ),
        max_tokens=900,
        evaluator=_bash_evaluator({"logs/app.log": BASH_DATA["logs/app.log"]}, [
            ("out_contains", "db1 2"),
            ("out_contains", "db2 1"),
            ("out_contains", "UNIKALNE: 2"),
        ]),
        solution="""set -euo pipefail

grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort | uniq -c | sort -rn | awk '{print $2, $1}'
echo "UNIKALNE: $(grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort -u | wc -l)"
""",
    ),
    # ----------------------------------------------------------- POWERSELL
    Task(
        key="pwsh-procesy", domain="bash", difficulty=2, lang="pl", tags=["powershell"],
        title="PowerShell: top procesy po pamięci",
        prompt=(
            "Napisz polecenie PowerShell, które wypisze 5 procesów zużywających najwięcej pamięci "
            "(`Name`, `WS` w MB), posortowane malejąco. Użyj `Get-Process`, `Sort-Object` i `Select-Object`."
        ),
        max_tokens=300,
        evaluator=_ps_evaluator(
            [r"Get-Process", r"Sort-Object\s+WS\s+-Descending|Sort-Object\s+-Property\s+WS"],
            [r"\bwrite-host\b"],
        ),
        expect="Get-Process | Sort-Object WS -Descending | Select-Object -First 5 Name, WS",
    ),
    Task(
        key="pwsh-pliki", domain="bash", difficulty=2, lang="pl", tags=["powershell"],
        title="PowerShell: filtrowanie plików po dacie",
        prompt=(
            "Napisz polecenie PowerShell, które znajdzie w `C:\\logs` pliki `.log` starsze niż 30 dni "
            "i wypisze ich nazwy oraz rozmiar. Użyj `Get-ChildItem`, `Where-Object` i porównania z `(Get-Date).AddDays(-30)`."
        ),
        max_tokens=400,
        evaluator=_ps_evaluator(
            [r"Get-ChildItem", r"-Filter\s+\"?\*\.log", r"Where-Object|Where-Object|\?", r"AddDays\s*\(\s*-30\s*\)"],
            [r"Remove-Item"],
        ),
        expect="Get-ChildItem C:\\logs -Filter *.log | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-30) }",
    ),
    Task(
        key="pwsh-erroraction", domain="bash", difficulty=3, lang="pl", tags=["powershell"],
        title="PowerShell: obsługa błędów i tryb ścisły",
        prompt=(
            "Napisz krótki skrypt PowerShell, który (1) ustawia `$ErrorActionPreference = 'Stop'`, "
            "(2) używa `try/catch/finally`, (3) w `catch` zapisuje `$_.Exception.Message` i zwraca kod "
            "wyjścia 1 (`exit 1`)."
        ),
        max_tokens=400,
        evaluator=_ps_evaluator(
            [r"\$ErrorActionPreference\s*=\s*['\"]Stop", r"\btry\b", r"\bcatch\b", r"\bfinally\b", r"exit\s+1"],
        ),
        expect="ErrorActionPreference=Stop, try/catch/finally, exit 1",
    ),
    # ---------------------------------------------------------------- CMD
    Task(
        key="cmd-petla", domain="bash", difficulty=2, lang="pl", tags=["cmd"],
        title="cmd.exe: pętla i warunek",
        prompt=(
            "Napisz skrypt `cmd.exe` (batch), który w pętli `for` przejdzie po plikach `*.txt` w katalogu "
            "bieżącym i wypisze ich nazwy oraz rozmiar w bajtach (użyj `%~z`). Pętla ma obsłużyć brak plików "
            "bez błędu."
        ),
        max_tokens=700,
        evaluator=_ps_evaluator(
            [r"for\s+%%?\w+\s+in\s*\(\s*\*\.txt", r"%~z", r"echo"],
            [r"del\s+/f"],
        ),
        expect="for %%f in (*.txt) do echo %%~nxf %%~zf",
    ),
    Task(
        key="cmd-zmienne", domain="bash", difficulty=2, lang="pl", tags=["cmd"],
        title="cmd.exe: zmienne i kody wyjścia",
        prompt=(
            "Napisz skrypt batch, który (1) zapisuje wynik polecenia `dir /b` w zmiennej przez `for /f`, "
            "(2) sprawdza `%errorlevel%` i (3) kończy się `exit /b 0` lub `exit /b 1` zależnie od wyniku."
        ),
        max_tokens=550,
        evaluator=_ps_evaluator(
            [r"setlocal", r"for\s+/f", r"errorlevel", r"exit\s+/b\s+[01]"],
        ),
        expect="setlocal\nfor /f \"delims=\" %%i in ('dir /b') do set \"PLIKI=%%i\"\nif %errorlevel% neq 0 exit /b 1\nexit /b 0",
    ),
    # --------------------------------------------------------- CLI / narzędzia
    Task(
        key="cli-jq", domain="bash", difficulty=2, lang="pl",
        title="CLI: jq do ekstrakcji danych",
        prompt=(
            "Masz plik `data.json` z listą obiektów `{\"name\": \"x\", \"size\": 12}`. Napisz polecenie z `jq`, "
            "które wypisze nazwy obiektów o `size > 10`, posortowane po `size` malejąco, w formacie `name: size`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _jq(text),
        expect='jq -r \'[.[] | select(.size > 10)] | sort_by(.size) | reverse[] | "\\(.name): \\(.size)"\' data.json',
    ),
    Task(
        key="cli-grep-ripgrep", domain="bash", difficulty=2, lang="pl",
        title="CLI: wyszukiwanie w kodzie",
        prompt=(
            "Napisz polecenie `rg` (ripgrep), które znajdzie w katalogu `src/` wszystkie wystąpienia "
            "`TODO:` lub `FIXME:` w plikach `.py`, pokaże numery linii, pominie katalog `venv` i wypisze "
            "tylko policzone wystąpienia per plik."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _rg(text),
        expect="rg -n -g '*.py' -g '!venv' -e 'TODO:|FIXME:' --count-matches src/",
    ),
    Task(
        key="cli-xargs", domain="bash", difficulty=3, lang="pl",
        title="CLI: potoki i xargs",
        prompt=(
            "Napisz potok powłoki, który znajdzie w `./build` pliki `.tmp`, posortuje je po rozmiarze malejąco, "
            "wypisze 10 największych i bezpiecznie je usunie (obsługa spacji w nazwach). Użyj `find`, `xargs`."
        ),
        max_tokens=500,
        evaluator=_ps_evaluator(
            [r"find\s+\./build", r"-name\s+['\"]\*\.tmp", r"xargs", r"-0|-print0"],
            [r"xargs\s+rm\s+-rf\s+/\b"],
        ),
        expect="find ./build -name '*.tmp' -print0 | xargs -0 ... rm",
    ),
]


def _bash_safe_script(text: str) -> tuple[float, str]:
    script = _extract_script(text)
    if not script.strip():
        return 0.0, "brak skryptu bash"
    # UWAGA: prompt SAM wymienia `set -euo pipefail` i `raport.txt`, więc sprawdzanie
    # obecności tych napisów dawało punkty za przepisanie treści zadania. Oceniamy
    # KONKRETNĄ implementację, której w prompcie nie ma.
    env_assignment = re.search(r"^count=\$\(", script, re.M) or re.search(r"^\w+=\$\([^)]*find", script, re.M)
    checks = {
        "set -euo pipefail": bool(re.search(r"set\s+-euo\s+pipefail|set\s+-eu\s+-o\s+pipefail", script)),
        "walidacja argumentu": bool(re.search(r"\[\s*-[zdne]\s+\"?\$\{?1|\{\s*-[zdn]\s+\"\$\{?1", script)),
        "nie używa ls|wc": not re.search(r"ls\s*[^\n|]*\|\s*wc\s+-l", script),
        "liczy przez zmienną": bool(env_assignment),
        "zapis przez printf lub redirect": bool(re.search(r"printf\s+[\'\"]PLIKI", script) or
                                               re.search(r">\s*raport\.txt|>>\s*raport\.txt", script)),
        "find z filtrem .log": bool(re.search(r"find\s+[^\n]*-name\s+[\'\"]\*\.log", script)),
    }
    # „nie używa ls|wc" jest prawdziwe o dowolnym tekście — bez spełnionego
    # WYMAGANIA (set/pipefail, walidacja, liczenie) odpowiedź dostaje zero.
    wymagania = [v for k, v in checks.items() if k != "nie używa ls|wc"]
    if not any(wymagania):
        return 0.0, "brak skryptu spełniającego wymagania | " + " | ".join(
            f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())
    score = sum(checks.values()) / len(checks)
    return score, " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _jq(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "jq": "jq" in body,
        "select size": "select" in body and "size" in body,
        "sort_by": "sort_by" in body or "sort" in body,
        "reverse/descending": "reverse" in body or "descending" in body or "-r" in body,
        "format name: size": "name" in body and ":" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _rg(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "rg": "rg " in body or body.strip().startswith("rg"),
        "glob py": "*.py" in body or "-t py" in body,
        "wykluczenie venv": "venv" in body,
        "TODO/FIXME": "todo" in body.lower() and "fixme" in body.lower(),
        "numery linii": "-n" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-bezpieczny-skrypt
# verifier_kind=consistency
# execution_requirement=always
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""bash-bezpieczny-skrypt — Bash: bezpieczny skrypt (set -euo pipefail)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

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

_T: list[Task] = [
    Task(
        key="bash-bezpieczny-skrypt", domain="bash", level=3, lang="pl",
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
    )
]


def fill() -> None:
    register(_T)

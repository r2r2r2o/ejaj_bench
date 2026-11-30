# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-logi-bledow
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
"""bash-logi-bledow — Bash: zliczanie błędów z logów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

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

def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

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

_T: list[Task] = [
    Task(
        key="bash-logi-bledow", domain="bash", level=2, lang="pl",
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
    )
]


def fill() -> None:
    register(_T)

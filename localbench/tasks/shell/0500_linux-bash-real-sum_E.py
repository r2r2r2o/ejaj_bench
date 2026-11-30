# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-bash-real-sum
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
"""linux-bash-real-sum — Bash: parsowanie CSV (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import sh_eval_from

def _csv_script(text: str) -> tuple[float, str]:
    from localbench.util import extract_code


    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    cases = [
        ("id,nazwa,kwota\n1,alfa,10.50\n2,beta,99.99\n3,gamma,5.25\n", "SUMA: 115.74\nMAX: 2\n"),
        ("id,nazwa,kwota\na,A,-9\nb,B,-2\nc,C,-4\n", "SUMA: -15.00\nMAX: b\n"),
        ("id,nazwa,kwota\nx,X,-1\ny,Y,0\nz,Z,-2\n", "SUMA: -3.00\nMAX: y\n"),
    ]
    results = [_run_bash(script, {"data.csv": data}, [("stdout_exact", expected), ("exit_zero", "EXIT=0")])
               for data, expected in cases]
    return min(score for score, _ in results), " | ".join(detail for _, detail in results)

def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)

_T: list[Task] = [
    Task(key="linux-bash-real-sum", domain="linux", level=2, lang="pl", title="Bash: parsowanie CSV (realny test)",
         prompt=("Napisz skrypt bash, który z pliku `data.csv` (kolumny `id,nazwa,kwota`, separator przecinek, "
                 "pierwsza linia to nagłówek) wypisze `SUMA: <suma>` z dwoma miejscami po przecinku oraz "
                 "`MAX: <id>` dla wiersza z największą kwotą. Plik istnieje w katalogu roboczym.\n"
                 "Zwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _csv_script(text)),
         expect="awk -F',' 'NR>1 {s+=$3; if (NR==2 || $3>m) {m=$3; id=$1}} END {printf \"SUMA: %.2f\\nMAX: %s\\n\", s, id}' data.csv")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-bash-real-parse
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""linux-bash-real-parse — Bash: parsowanie logów do CSV (realny test)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import sh_eval_from

def _levels_script(text: str) -> tuple[float, str]:
    from localbench.util import extract_code


    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    log = ("2026-11-10 10:00:01 INFO start\n2026-11-10 10:00:02 ERROR db\n"
           "2026-11-10 10:00:03 WARN retry\n2026-11-10 10:00:04 ERROR timeout\n")
    # Dozwolona jest dowolna kolejność remisujących INFO i WARN.
    score_a, detail_a = _run_bash(script, {"app.log": log},
        [("stdout_exact", "ERROR 2\nINFO 1\nWARN 1\n"), ("exit_zero", "EXIT=0")])
    if score_a == 1:
        return score_a, detail_a
    score_b, detail_b = _run_bash(script, {"app.log": log},
        [("stdout_exact", "ERROR 2\nWARN 1\nINFO 1\n"), ("exit_zero", "EXIT=0")])
    return max(score_a, score_b), detail_a + " | " + detail_b

def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)

_T: list[Task] = [
    Task(key="linux-bash-real-parse", domain="linux", level=3, lang="pl", title="Bash: parsowanie logów do CSV (realny test)",
         prompt=("Z pliku `app.log` wypisz linie `POZIOM liczba` (np. `ERROR 3`) dla każdego poziomu, "
                 "posortowane malejąco po liczbie. Format każdej linii: `POZIOM liczba`.\n"
                 "Przykładowe linie: `2026-11-10 10:00:01 INFO start`, `2026-11-10 10:00:02 ERROR db`, "
                 "`2026-11-10 10:00:03 WARN retry`, `2026-11-10 10:00:04 ERROR timeout`.\n"
                 "Zwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _levels_script(text)),
         expect="awk '{print $3}' app.log | sort | uniq -c | sort -rn | awk '{print $2, $1}'")
]


def fill() -> None:
    register(_T)

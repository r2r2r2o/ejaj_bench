# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-bash-real-rename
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
"""linux-bash-real-rename — Bash: masowa zmiana nazw (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import sh_eval_from

def _rename_script(text: str) -> tuple[float, str]:
    from localbench.util import extract_code


    script = extract_code(text or "", ("bash", "sh", "shell")) or ""
    if not script.strip():
        return 0.0, "brak skryptu bash"
    files = {"raport-2024-01.txt": "a", "raport-2024-02.txt": "b", "inne.txt": "c"}
    score, detail = _run_bash(script, files,
                     [("file_exact", "2024-01-raport.txt::a"), ("file_exact", "2024-02-raport.txt::b"),
                      ("file_absent", "raport-2024-01.txt"), ("file_absent", "raport-2024-02.txt"),
                      ("file_exact", "inne.txt::c"), ("exit_zero", "EXIT=0")])
    # Częściowy wynik 4/6 dla samego cp przekraczał próg zaliczenia,
    # choć źródła pozostały na miejscu. Wszystkie warunki są konieczne.
    return (1.0 if score == 1.0 else 0.0), detail

def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)

_T: list[Task] = [
    Task(key="linux-bash-real-rename", domain="linux", level=2, lang="pl", title="Bash: masowa zmiana nazw (realny test)",
         prompt=("W katalogu są pliki `raport-2024-01.txt`, `raport-2024-02.txt`, ... Napisz skrypt, który "
                 "zmieni nazwy na `2024-01-raport.txt` (data na początek). Nie używaj `rename` (może nie być "
                 "zainstalowany).\nZwróć skrypt w ```bash."),
         max_tokens=600,
         evaluator=sh_eval_from(lambda text, _r=(""): _rename_script(text)),
         expect="for f in raport-*.txt; do mv \"$f\" \"$(echo $f | sed -E 's/raport-([0-9-]+)\\.txt/\\1-raport.txt/')\"; done")
]


def fill() -> None:
    register(_T)

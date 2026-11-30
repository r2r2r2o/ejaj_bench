# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cli-grep-ripgrep
# verifier_kind=consistency
# execution_requirement=always
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""cli-grep-ripgrep — CLI: wyszukiwanie w kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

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

_T: list[Task] = [
    Task(
        key="cli-grep-ripgrep", domain="bash", level=2, lang="pl",
        title="CLI: wyszukiwanie w kodzie",
        prompt=(
            "Napisz polecenie `rg` (ripgrep), które znajdzie w katalogu `src/` wszystkie wystąpienia "
            "`TODO:` lub `FIXME:` w plikach `.py`, pokaże numery linii, pominie katalog `venv` i wypisze "
            "tylko policzone wystąpienia per plik."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _rg(text),
        expect="rg -n -g '*.py' -g '!venv' -e 'TODO:|FIXME:' --count-matches src/",
    )
]


def fill() -> None:
    register(_T)

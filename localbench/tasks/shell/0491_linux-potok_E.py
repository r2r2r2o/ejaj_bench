# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-potok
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
"""linux-potok — Linux: potok — 3 najczęstsze kody

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _top_ip(text: str) -> tuple[float, str]:
    body = (text or "").replace("`", "")
    checks = {
        "awk": "awk" in body,
        "uniq -c": "uniq -c" in body or "uniq -c" in body,
        "sort": "sort" in body,
        "sort -nr": "sort -nr" in body or "-nr" in body or "-rn" in body,
        "head -5": "head -5" in body or "head -n 5" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="linux-potok", domain="linux", level=2, lang="pl", title="Linux: potok — 3 najczęstsze kody",
         prompt=("W pliku `access.log` (format Apache) wypisz 5 najczęstszych adresów IP w formacie `IP liczba`. "
                 "Użyj potoku: `awk` + `sort` + `uniq` + `sort -nr` + `head`.\nZwróć polecenie w ```bash."),
         max_tokens=550,
         evaluator=lambda text, _r=(""): _top_ip(text),
         expect="awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5 | awk '{print $2, $1}'")
]


def fill() -> None:
    register(_T)

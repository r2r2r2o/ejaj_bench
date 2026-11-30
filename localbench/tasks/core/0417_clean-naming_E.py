# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=clean-naming
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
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
"""clean-naming — Czysty kod: nazewnictwo i komentarze

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _clean_naming(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "nazwy": any(k in body for k in ("nazw", "calc", "czyteln")),
        "komentarze": any(k in body for k in ("komentar", "#", "zbędn")),
        "magiczna liczba": any(k in body for k in ("1.23", "magicz", "stał", "stala")),
        "zagnieżdżenie/długość": any(k in body for k in ("zagnieżdż", "poziom", "dług", "early return", "wcześnie")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="clean-naming", domain="programowanie", level=2, lang="pl",
        title="Czysty kod: nazewnictwo i komentarze",
        prompt=(
            "Oceń fragment kodu pod kątem czystości (nazwy, komentarze, długość funkcji) i podaj 3 konkretne "
            "poprawki. Każda w osobnej linii.\n\n"
            "```python\n"
            "def calc(d):\n"
            "    # petla\n"
            "    s = 0\n"
            "    for i in d:\n"
            "        if i['t'] == 1 and i['s'] > 0 and i['d'] is not None:\n"
            "            s += i['a'] * 1.23\n"
            "    return s  # zwraca sume\n"
            "```"
        ),
        max_tokens=750,
        evaluator=lambda text, _r=(""): _clean_naming(text),
        expect="nazwy (calc, s, d), komentarze zbędne, magiczna liczba 1.23 → stała, długość/poziom zagnieżdżenia",
    )
]


def fill() -> None:
    register(_T)

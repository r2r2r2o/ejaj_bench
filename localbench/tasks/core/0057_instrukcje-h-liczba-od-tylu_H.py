# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instrukcje-h-liczba-od-tylu
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""instrukcje-h-liczba-od-tylu — Instrukcje: liczba mnoga od końca (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _slowa_od_tylu(text: str, _reference: str = '') -> tuple[float, str]:
    """Ścisły wynik listy: dwa małe słowa, we właściwej kolejności."""
    import re
    body = (text or '').strip()
    good = bool(re.fullmatch(r'werandzie\s*,\s*smaczny[.]?', body))
    return (1.0 if good else 0.0), 'poprawna lista' if good else 'oczekiwano: werandzie, smaczny'

_T: list[Task] = [
    Task(key='instrukcje-h-liczba-od-tylu', domain='instrukcje', level=4, tags=["edge"],
             title='Instrukcje: liczba mnoga od końca (H)',
             prompt='Wypisz słowa z tego zdania, które mają więcej niż 6 liter, w kolejności OD KOŃCA zdania, małymi literami. Zdanie: „Szybki kot zjadł smaczny obiad na werandzie”.',
             max_tokens=900,
             evaluator=_slowa_od_tylu,
             solution='werandzie, smaczny',
             expect='werandzie, smaczny')
]


def fill() -> None:
    register(_T)

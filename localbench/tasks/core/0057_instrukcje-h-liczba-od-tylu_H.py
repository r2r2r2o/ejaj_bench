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

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
import re


def _slowa_od_tylu(text: str, _reference: str = '') -> tuple[float, str]:
    """Dokładnie dwa słowa małymi literami, od końca: „werandzie”, „smaczny”.

    Separator (przecinek, spacja, nowa linia, punkty listy), oznaczenia Markdown i etykieta
    („Słowa:”) nie są treścią; każde inne słowo, inna kolejność albo wielka litera tak."""
    if '```' in (text or ''):
        return 0.0, 'lista słów w bloku kodu zamiast zwykłego tekstu'  # kontrakt regresji test_1234
    body = presentation_text(text)
    body = re.sub(r'^\s*(?:słowa|wynik|odpowiedź|lista)\s*:\s*', '', body, flags=re.I)
    words = re.findall(r'[^\W\d_]+', re.sub(r'(?m)^\s*(?:[-*•]|\d+[.)])\s+', '', body))
    good = words == ['werandzie', 'smaczny']
    return (1.0 if good else 0.0), 'poprawna lista' if good else f'oczekiwano: werandzie, smaczny; jest: {words}'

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

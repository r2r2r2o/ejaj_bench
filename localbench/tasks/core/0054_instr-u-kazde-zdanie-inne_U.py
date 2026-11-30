# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-kazde-zdanie-inne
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
"""instr-u-kazde-zdanie-inne — Instrukcje: każde zdanie z innym początkiem (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _cztery_zdania(text: str, _reference: str = '') -> tuple[float, str]:
    """Kontrola wymienionych warunków formatu, bez oceny semantycznej tematu."""
    import re
    body = (text or '').strip()
    fenced = re.fullmatch(r'```(?:python|text)?\s*\n(.*?)\n```', body, re.I | re.S)
    if fenced:
        body = fenced.group(1).strip()
    sentences = re.findall(r'[^.!?]+[.!?]', body)
    complete = bool(sentences) and ''.join(sentences).strip() == body
    if not complete or len(sentences) != 4:
        return 0.0, 'wymagane dokładnie cztery zakończone zdania'
    cleaned = [s.strip() for s in sentences]
    initials = [s[0].casefold() for s in cleaned if s and s[0].isalpha()]
    if len(initials) != 4 or len(set(initials)) != 4:
        return 0.0, 'zdania muszą zaczynać się różnymi literami'
    if 'w' in body.casefold():
        return 0.0, 'niedozwolona litera w'
    if not re.search(r'(?i)\befekty[.!?]$', cleaned[-1]):
        return 0.0, 'ostatnie zdanie musi kończyć się słowem efekty'
    return 1.0, 'spełniono cztery wymagania strukturalne'

_T: list[Task] = [
    Task(key='instr-u-kazde-zdanie-inne', domain='instrukcje',
             level=6,
             tags=[],
             title='Instrukcje: każde zdanie z innym początkiem (U)',
             prompt='Napisz cztery zdania o elastycznej organizacji obowiązków. Każde zdanie musi zaczynać się inną literą, żadne nie może zawierać litery „w”, a ostatnie musi kończyć się słowem „efekty”.',
             max_tokens=1100,
             evaluator=_cztery_zdania,
             solution='Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.', expect="""Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.""")
]


def fill() -> None:
    register(_T)

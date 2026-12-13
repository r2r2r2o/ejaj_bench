# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-sprzecznosc-warunkow
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-h-sprzecznosc-warunkow — Wnioskowanie: dwa warunki, jedno rozwiązanie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_PEOPLE = {'adam': r'adam\w*', 'borys': r'borys\w*', 'cezary': r'cezar\w*'}
_JOBS = {'lekarz': r'lekarz\w*', 'prawnik': r'prawnik\w*', 'inzynier': r'inzynier\w*'}
_SOLUTION = {'adam': 'lekarz', 'borys': 'prawnik', 'cezary': 'inzynier'}
_JOB = '|'.join(f'(?P<{k}>{v})' for k, v in _JOBS.items())
_LINK = r'\s*(?:—|–|-|:|=|→|->|\bjest\b|\bto\b|\bmusi\s+byc\b|\bzostaje\b|\bpozostaje\b)\s*(?:(?!nie\b)\w+\s+)??'
_ALTERNATIVE = re.compile(r'\s*(?:,\s*)?(?:lub|albo|czy|or)\b')
# Kroki eliminacji: Cezary (dwa zakazy) → inżynier; zastosowany zakaz Adama.
_CEZARY_STEP = re.compile(r'\b(?:nie|odpad\w*|wyklucz\w*|jedyn\w*|pozostal\w*|zostaje|tylko)\b')
_ADAM_STEP = re.compile(r'\badam\w*\b[^.;\n]*?\bnie\b[^.;\n]*?\bprawnik')


def _assignments(body: str) -> dict[str, set[str]]:
    found: dict[str, set[str]] = {p: set() for p in _PEOPLE}
    for person, stem in _PEOPLE.items():
        forward = re.compile(rf'\b{stem}\b{_LINK}(?:{_JOB})')
        backward = re.compile(rf'(?:{_JOB})\s+(?:jest|zostaje|pozostaje)\s+{stem}\b')
        for pattern in (forward, backward):
            for match in pattern.finditer(body):
                if not _ALTERNATIVE.match(body, match.end()):
                    found[person].add(next(k for k in _JOBS if match.group(k)))
        # „a dla Borysa prawnik” (czasownik wspólny z poprzednim członem)
        for match in re.finditer(rf'\bdla\s+{stem}\s+(?:{_JOB})\b(?!\s+(?:odpada|nie)\b)', body):
            found[person].add(next(k for k in _JOBS if match.group(k)))
        # „Borysowi zostaje prawnik”, „Cezary nie jest lekarzem, więc jest inżynierem”
        others = [s for p, s in _PEOPLE.items() if p != person]
        for match in re.finditer(rf'\b{stem}\b(?:\s+(?:zostaje|pozostaje)\s+(?:mu\s+)?|[^.;\n]*?\b(?:wiec|zatem|'
                                 rf'czyli|stad)\s+(?:mu\s+)?(?:jest|zostaje|pozostaje|musi\s+byc|'
                                 rf'moze\s+byc\s+tylko)\s+|[^.;\n]*?(?:→|->|=>)\s*)(?:(?!nie\b)\w+\s+)??(?:{_JOB})',
                                 body):
            if not _ALTERNATIVE.match(body, match.end()) and not any(re.search(rf'\b{s}\b', match[0]) for s in others):
                found[person].add(next(k for k in _JOBS if match.group(k)))
    return found


def _professions(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5 za pełne, niesprzeczne przypisanie; 0,5 za uzasadnienie: zdanie wyprowadzające
    inżyniera dla Cezarego z eliminacji oraz zastosowany zakaz „Adam nie jest prawnikiem”."""
    body = fold_diacritics(presentation_text(text)).casefold()
    found = _assignments(body)
    assigned = all(found[p] == {job} for p, job in _SOLUTION.items())
    sentences = re.split(r'[.;\n]', body)
    steps = (any(re.search(r'\bcezar', s) and re.search(r'\binzynier', s) and _CEZARY_STEP.search(s)
                 for s in sentences)
             and bool(_ADAM_STEP.search(body)))
    return assigned / 2 + steps / 2, f'przypisania: {found}, kroki: {steps}'



_T: list[Task] = [
    Task(key="wniosk-h-sprzecznosc-warunkow", domain="wnioskowanie", level=4,
             tags=["edge"],
             title="Wnioskowanie: dwa warunki, jedno rozwiązanie (H)",
             prompt=(
                 "Trzech kolegów — Adam, Borys i Cezary — ma różne zawody: lekarz, prawnik, "
                 "inżynier. Wiadomo, że Adam nie jest prawnikiem, a Cezary nie jest lekarzem "
                 "ani prawnikiem. Kto jest kim? Uzasadnij krok po kroku."
             ),
             max_tokens=700,
             evaluator=_professions,
             solution=(
                 "Od najbardziej ograniczającego warunku: CEZARY nie jest LEKARZEM ani PRAWNIKIEM, "
                 "więc zostaje mu INŻYNIER. Skoro Cezary jest inżynierem, ADAM (który nie jest "
                 "PRAWNIKIEM) może być tylko LEKARZEM — inżynier jest już zajęty. Wtedy dla "
                 "BORYSA zostaje PRAWNIK. Sprawdzenie: wszystkie trzy zawody użyte raz, żaden "
                 "warunek niełamany. Odpowiedź: Adam — lekarz, Borys — prawnik, Cezary — inżynier."
             ),
             expect="Cezary inżynier (wyklucza lekarza i prawnika), Adam lekarz (nie prawnik), "
                    "Borys prawnik.")
]


def fill() -> None:
    register(_T)

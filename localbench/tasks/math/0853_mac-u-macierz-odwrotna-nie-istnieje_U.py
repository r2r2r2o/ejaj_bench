# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-u-macierz-odwrotna-nie-istnieje
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""mac-u-macierz-odwrotna-nie-istnieje — Macierze: odwracanie macierzy osobliwej (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_SINGULAR = re.compile(
    r'\bmacierz\b[^.;\n]{0,40}\b(?:jest\s+(?:osobliw\w*|nieodwracaln\w*)|nie\s+ma\s+odwrotnosci)|'
    r'\b(?:odwrotnosc\s+nie\s+istnieje|nie\s+(?:ma\s+odwrotnosci|da\s+sie\s+odwrocic))\b|'
    r'\b(?:wyznacznik|det\s*\(\s*a\s*\))\s*(?:jest\s+|wynosi\s*|=\s*)?(?:0\b|zerem\b)|'
    r'\b(?:niezerow\w*\s+jadro|niedobor\s+rzedu)\b'
)
_NUMERIC = re.compile(
    r'\b(?:dziel\w*|odwrotnosc)\b[^.;\n]{0,75}\b'
    r'(?:(?:mal\w*|blisk\w*\s+zer\w*)\s+(?:liczb\w*|wartosc\w*|pivot\w*|wyznacznik\w*)|'
    r'(?:taka|tak\w*)\s+wartosc\w*)|'
    r'\b(?:mal\w*|blisk\w*\s+zer\w*)\s+(?:liczb\w*|wartosc\w*|pivot\w*|wyznacznik\w*)'
    r'[^.;\n]{0,60}\b(?:odwrotnosc|dziel\w*|wzmacnia\w*|ogromn\w*)'
)
_DIAGNOSTIC = re.compile(
    r'\b(?:sprawdz\w*|policz\w*|oblicz\w*|zweryfikuj\w*|porownaj\w*)\b[^.;\n]{0,65}'
    r'\b(?:rzad|rzed\w*|rank|uwarunkowan\w*|cond|reszt\w*|residual|wartosc\w*\s+osobliw\w*|'
    r'svd|wyznacznik|czy\s+(?:a\s*\*?\s*x\s*=\s*b|wynik\s+spelnia))\b|'
    r'\|\|\s*a\s*\*?\s*x\s*-\s*b\s*\|\|'
)
_FALSE_CAUSE = re.compile(
    r'\bmacierz\s+jest\s+odwracaln\w*|\bodwrotnosc\s+istnieje\b|'
    r'\bwyznacznik\s+nie\s+jest\s+zerem\b|'
    r'\b(?:program|wynik)\b[^.;\n]{0,35}\bna\s+pewno\s+poprawn\w*\b'
)


def _singular_system(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    if _FALSE_CAUSE.search(body):
        return 0.0, 'odpowiedź potwierdza odwracalność lub poprawność wyniku'
    checks = (bool(_SINGULAR.search(body)), bool(_NUMERIC.search(body)), bool(_DIAGNOSTIC.search(body)))
    return sum(checks) / 3, f'osobliwość / arytmetyka / diagnoza: {checks}'

_T: list[Task] = [
    Task(key='mac-u-macierz-odwrotna-nie-istnieje', domain='macierze',
             level=6,
             tags=[],
             title='Macierze: odwracanie macierzy osobliwej (U)',
             prompt='Układ równań ma nieskończenie wiele rozwiązań, a program obliczający macierz odwrotną zwraca ogromne liczby i „rozwiązanie”, które nie spełnia równań. Co się dzieje i jak wykryć problem?',
             max_tokens=1100,
              evaluator=_singular_system,
             solution='Macierz jest OSOBLIWA (WYZNACZNIK równy zeru), więc odwrotność nie istnieje, a układ ma nieskończenie wiele rozwiązań. Program nie zgłasza błędu, bo numerycznie wyznacznik jest BLISKI zera, ale nie dokładnie zerowy — dzielenie przez taką wartość daje ogromne liczby i wynik wygląda „poważnie”, choć nie spełnia równań. Wykrycie: policzyć RZĄD macierzy (rząd mniejszy od wymiaru = osobliwość) i sprawdzić, czy wynik spełnia układ w granicach błędu (RESZTA). Druga miara to WSKAŹNIK UWARUNKOWANIA: duża liczba oznacza, że drobne zaburzenia danych powodują ogromne zmiany rozwiązania, więc wynikowi nie można ufać. Praktyka: zamiast odwracać macierz, rozwiązać układ metodą z rozkładem (LU z pivotem, QR) i sprawdzić zakres rzędu — to tańsze i stabilniejsze.', expect="""Macierz jest OSOBLIWA (WYZNACZNIK równy zeru), więc odwrotność nie istnieje, a układ ma nieskończenie wiele rozwiązań. Program nie zgłasza błędu, bo numerycznie wyznacznik jest BLISKI zera, ale nie dokładnie zerowy — dzielenie przez taką wartość daje ogromne liczby i wynik wygląda „poważnie”, choć nie spełnia równań. Wykrycie: policzyć RZĄD macierzy (rząd mniejszy od wymiaru = osobliwość) i sprawdzić, czy wynik spełnia układ w granicach błędu (RESZTA). Druga miara to WSKAŹNIK UWARUNKOWANIA: duża liczba oznacza, że drobne zaburzenia danych powodują ogromne zmiany rozwiązania, więc wynikowi nie można ufać. Praktyka: zamiast odwracać macierz, rozwiązać układ metodą z rozkładem (LU z pivotem, QR) i sprawdzić zakres rzędu — to tańsze i stabilniejsze.""")
]


def fill() -> None:
    register(_T)

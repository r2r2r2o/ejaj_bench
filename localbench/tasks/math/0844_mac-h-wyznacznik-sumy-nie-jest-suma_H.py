# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-h-wyznacznik-sumy-nie-jest-suma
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
"""mac-h-wyznacznik-sumy-nie-jest-suma — Macierze: wyznacznik sumy to nie suma wyznaczników (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION, decimal_result
from localbench.util import fold_diacritics

_DETERMINANT = re.compile(
    r'\bdet\s*\(\s*a\s*\+\s*b\s*\)\s*=\s*|'
    r'\b(?:determinant\s+sumy|wyznacznik(?:\s+(?:sumy|takiej\s+macierzy))?|'
    r'(?:poprawna\s+)?odpowiedz|wynik)\s*(?:[:=]|\b(?:to|wynosi)\b)\s*'
)
_LINEAR_ROWS = re.compile(
    r'(?<!nie )\bwieloliniow\w*\s+(?:wzgledem|w|po)\s+(?:wiersz\w*|kolumn\w*)|'
    r'(?<!nie )\bliniow\w*\s+(?:wzgledem|w|po)\s+(?:(?:jedn\w*|kazd\w*)\s+)?'
    r'(?:wiersz\w*|kolumn\w*)(?:\s+osobno|\s+przy\s+ustalon\w*\s+pozostal\w*)?'
)
_SCALAR_LINEAR = re.compile(
    r'\bliniow\w*\s+(?:jest\s+)?mnozeni\w*\s+(?:macierz\w*\s+)?przez\s+skalar|'
    r'\b[a-z]\s*\(\s*a\s*\+\s*b\s*\)\s*=\s*[a-z]\s*a\s*\+\s*[a-z]\s*b\b'
)
_FALSE_LINEARITY = re.compile(
    r'\bdet\s*\(\s*2\s*a\s*\)\s*=\s*2\s*[·*]?\s*det\b|'
    r'\bliniow\w*\s+wzgledem\s+wszystkich\s+(?:wiersz\w*|kolumn\w*)\s+naraz'
)


def _determinant_of_sum(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold().replace(r'\det', 'det').replace(r'\cdot', '·')
    labels = list(_DETERMINANT.finditer(body))
    result = False
    fields = []
    for label in labels:
        remainder = body[label.end():]
        correction = list(CORRECTION.finditer(remainder))
        if correction and label == labels[-1]:
            remainder = remainder[correction[-1].end():].lstrip()
        field = re.split(r'\.(?!\d)|[;\n]|,\s*(?:bo|a\s+nie|gdyz)\b', remainder, maxsplit=1)[0]
        if re.match(r'\s*(?:det\s+[a-z]\s*\+|\bdet\s*\(\s*a\s*\)\s*\+)', field):
            continue
        fields.append(not ALTERNATIVE.search(field) and (
            field.strip() == 'cztery' or decimal_result(field.split('=')[-1]) == 4
        ))
    if fields:
        result = all(fields)
    linearity = bool((_LINEAR_ROWS.search(body) or _SCALAR_LINEAR.search(body)) and not _FALSE_LINEARITY.search(body))
    return (result + linearity) / 2, f'wyznacznik sumy / wskazanie liniowości: {result}, {linearity}'

_T: list[Task] = [
    Task(key="mac-h-wyznacznik-sumy-nie-jest-suma", domain="macierze",
             level=4, tags=["edge"],
             title="Macierze: wyznacznik sumy to nie suma wyznaczników (H)",
             prompt=(
                 "Student liczy wyznacznik macierzy A + B i korzysta z reguły „det(A + B) = "
                 "det A + det B”, bo tak samo działa przecież mnożenie przez skalar. "
                 "Dla A = [[1, 0], [0, 1]] i B = [[1, 0], [0, 1]] wychodzi mu 1 + 1 = 2. "
                 "Policz poprawnie i wyjaśnij, która operacja naprawdę jest liniowa."
             ),
             max_tokens=850,
              evaluator=_determinant_of_sum,
             solution=(
                 "Poprawna odpowiedź to 4. Suma macierzy to [[2, 0], [0, 2]], czyli 2 razy "
                 "macierz jednostkowa, a WYZNACZNIK takiej macierzy wynosi 2 × 2 = 4. Reguła "
                 "„det(A + B) = det A + det B” po prostu nie istnieje — wyznacznik NIE JEST "
                 "LINIOWY względem dodawania macierzy (nie jest addytywny). Jest natomiast "
                 "multiplikatywny: det(A·B) = det A · det B, i jednorodny względem MNOŻENIA PRZEZ "
                 "SKALAR, ale tylko w jednym wierszu lub jednej kolumnie: det(kA) = k^n · det A "
                 "dla macierzy n×n, bo skalar mnoży wszystkie n wierszy. Dla n = 2 i k = 2 daje "
                 "to 4, a nie 2. Stąd bierze się złudzenie: „mnożenie przez skalar jest liniowe, "
                 "więc dodawanie też” — a to dwie różne operacje. Wyznacznik jest funkcją "
                 "wieloliniową (liniową po każdym wierszu OSOBNO, przy ustalonych pozostałych), "
                 "nie liniową po całej macierzy. Kontrprzykład z I + (−I) = 0: det(I) + det(−I) "
                 "= 1 + 1 = 2, a det(0) = 0."
             ),
             expect="""det(A+B) = 4, reguła addytywności nie istnieje; liniowy jest mnożnik skalara: det(kA) = k^n det A.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: [[2, 0], [0, 2]], 2 0, macierz 2i, 2·i, 2i, dwa razy, nie jest liniow, nie jest liniowy, nieliniow, nie jest addytywn.""")
]


def fill() -> None:
    register(_T)

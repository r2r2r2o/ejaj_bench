# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-v-wektory-wlasne-macierzy-osobliwej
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mac-v-wektory-wlasne-macierzy-osobliwej — Macierze: zerowa wartość własna i wektor (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_EIGENVALUE = re.compile(
    r'(?:\b(?:dla|przy)\s+(?:wartosci\s+wlasnej\s+)?(?:λ(?:_?\d+)?\s*=\s*)?|'
    r'λ(?:_?\d+)?\s*(?:=|:)\s*)([+-]?\d{1,40})(?!\d|[.,]\d)'
)
_SPECTRUM = re.compile(
    r'\bwartosci\s+wlasne\s*(?:to|sa|wynosza|:|=)\s*'
    r'([+-]?\d{1,40}(?:(?:\s*[,;]\s*|\s+(?:i|oraz)\s+)[+-]?\d{1,40})*)'
)
_ENTRY = r'[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*\d{1,40})?'
_PAIR = re.compile(rf'[\[(]\s*({_ENTRY})\s*[,;]\s*({_ENTRY})\s*[\])]')
_COLUMN = re.compile(
    rf'\\begin\{{([bpv]?matrix)\}}\s*({_ENTRY})\s*\\\\\s*({_ENTRY})\s*\\end\{{\1\}}'
)
_BINOM = re.compile(rf'\\binom\s*\{{\s*({_ENTRY})\s*\}}\s*\{{\s*({_ENTRY})\s*\}}')
_EXPLANATION = re.compile(
    r'\b(?:wyznacznik\s+(?:0|zero|zerowy)|(?:nieodwracalnosc|osobliwosc)(?:\s+macierzy)?)'
    r'\s+(?:oznacza|znaczy|pociaga)(?:\s+tylko)?\s*,?\s+'
    r'(?:ze\s+)?(?:0\s+jest\s+wartoscia\s+wlasna|wartosc\s+wlasna\s+(?:0|zero))|'
    r'\b(?:nieodwracalnosc|osobliwosc)(?:\s+macierzy)?\s+nie\s+wyklucza\s+wektorow\s+wlasnych|'
    r'\ba\s+nie\s+(?:brak\s+wektorow\s+wlasnych|ze\s+macierz\s+nie\s+ma\s+wektorow\s+wlasnych)'
)
_FALSE_CLAIM = re.compile(
    r'\bstudent\s+ma\s+racje\b|'
    r'\b(?:zatem|wiec|wniosek\s*:)\s*(?:macierz\s+)?nie\s+ma\s+wektorow\s+wlasnych'
)


def _eigenpairs(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\lambda', 'λ').translate(str.maketrans('₁₂', '12'))
    body = body.replace(r'\left', '').replace(r'\right', '')
    body = _COLUMN.sub(r'(\2;\3)', body)
    body = _BINOM.sub(r'(\1;\2)', body)
    if _FALSE_CLAIM.search(body):
        return 0.0, 'odpowiedź potwierdza błędny wniosek studenta'

    declarations = list(_EIGENVALUE.finditer(body))
    lists = [{int(n) for n in re.findall(r'[+-]?\d+', m[1])} for m in _SPECTRUM.finditer(body)]
    values = {int(m[1]) for m in declarations}
    spectrum = values.issubset({0, 4}) and all(items == {0, 4} for items in lists)
    spectrum = spectrum and (values == {0, 4} or bool(lists))
    vectors = {0: [], 4: []}
    for i, marker in enumerate(declarations):
        eigenvalue = int(marker[1])
        if eigenvalue not in vectors:
            continue
        end = declarations[i + 1].start() if i + 1 < len(declarations) else len(body)
        vectors[eigenvalue].extend((scalar(m[1]), scalar(m[2])) for m in _PAIR.finditer(body, marker.end(), end))
    zero = bool(vectors[0]) and all(x is not None and y and x == -2 * y for x, y in vectors[0])
    four = bool(vectors[4]) and all(x is not None and y and x == 2 * y for x, y in vectors[4])
    checks = (bool(_EXPLANATION.search(body)), spectrum, zero, four)
    return sum(checks) / 4, f'wyjaśnienie / wartości / wektor λ=0 / wektor λ=4: {checks}'


_eigenpairs.requires = [['λ=0 oraz λ=4'], ['(-2,1)'], ['(2,1)'], ['Wyznacznik'], ['niezerowe wielokrotności']]

_T: list[Task] = [
    Task(key="mac-v-wektory-wlasne-macierzy-osobliwej", domain="macierze",
             level=5,
             title="Macierze: zerowa wartość własna i wektor (V)",
             prompt=(
                 "Macierz A = [[2, 4], [1, 2]] ma wyznacznik 0. Student twierdzi, że „skoro "
                 "wyznacznik jest zerem, to nie ma wektorów własnych, bo macierz nie jest "
                 "odwracalna”. Wyjaśnij, gdzie jest błąd, i podaj wartości i wektory własne."
             ),
             max_tokens=950,
              evaluator=_eigenpairs,
             solution=(
                 "Błąd: odwracalność nie ma nic wspólnego z istnieniem WEKTORÓW WŁASNYCH. "
                 "Równanie A·v = λ·v ma rozwiązanie dla każdej macierzy kwadratowej — wartości "
                 "własne to pierwiastki wielomianu charakterystycznego, a ten zawsze istnieje "
                 "(nad ciałem algebraicznie domkniętym). Wyznacznik 0 znaczy tylko, że JEDNA z "
                 "wartości własnych wynosi 0 — i to jest kluczowa obserwacja, a nie problem. "
                 "Dla A = [[2, 4], [1, 2]]: ślad = 4, wyznacznik = 0, więc wielomian λ² − 4λ = "
                 "λ(λ − 4) daje wartości własne 0 i 4. Dla λ = 0 rozwiązujemy A·v = 0, czyli "
                 "układ 2x + 4y = 0 i x + 2y = 0 — oba to samo równanie, rozwiązaniem jest CAŁA "
                 "PROSTA v = t·[2, 1] (albo [−2, −1], to ten sam kierunek). Dla λ = 4: A·v = 4v "
                 "daje −2x + 4y = 0, czyli v = [2, 1]? Nie — dla λ = 4 mamy x = 2y, więc wektor "
                 "[2, 1]. Uwaga: przy λ = 0 zbiorem wektorów własnych jest JĄDRO macierzy, "
                 "czyli przestrzeń zerowa — i dlatego mówi się „nieskończenie wiele”, a nie "
                 "„brak”. Sens geometryczny: macierz OSOBLIWA rzutuje płaszczyznę na prostą i "
                 "wszystko, co leży w jądrze, zapada się do zera — a to właśnie znaczy „wartość "
                 "własna 0”."
             ),
             expect="λ = 0 i λ = 4; dla 0 jądro (prosta v = [2,1]), bo osobliwość ≠ brak wektorów "
                    "własnych.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-u-idempotentna-i-rzut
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
"""mac-u-idempotentna-i-rzut — Macierze: A² = A, a macierz nie jest zerowa ani jednostkowa (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_BRACKETS = re.compile(r'\[\s*(\[[^\[\]]+\](?:\s*,\s*\[[^\[\]]+\])*)\s*\]')
_TEX = re.compile(r'\\begin\{([bpv]?matrix)\}(.*?)\\end\{\1\}', re.S)
_DIAGONAL = re.compile(r'(?:\\operatorname\{diag\}|\bdiag)\s*\(([^()]+)\)')
_EXAMPLE = re.compile(r'\ba\s*=\s*(?=\[\s*\[)')
_SQUARE = re.compile(r'\ba\s*(?:\^\s*\{?2\}?|[·*×]?\s*a\b)\s*=\s*')
_NAMED_PROJECTION = re.compile(
    r'\b(?:rzut\w*|projekcj\w*)\s+(?:ortogonaln\w*\s+)?na\s+'
    r'(?:os\b|pierwsza\s+os\b|druga\s+os\b|prosta\b|plaszczyzne\b|(?:pod)?przestrzen\b|(?:jej\s+)?obraz\b|im\b)'
)
_REPEAT = re.compile(
    r'\b(?:rzutowan\w*|rzut)\b[^.;\n]{0,80}(?:dwa\s+razy|powtorz\w*)[^.;\n]{0,60}'
    r'(?:to\s+samo|raz\b|nie\s+zmienia)|'
    r'\b(?:powtorzenie|ponown\w*)\b[^.;\n]{0,60}nie\s+zmienia'
)
_ORTHOGONAL = re.compile(r'(?<!nie )\b(?:rzut\w*|projekcj\w*)\s+(?:zawsze\s+)?ortogonaln\w*')
_WRONG_GEOMETRY = re.compile(
    r'\bzawsze\s+(?:jest\s+)?(?:to\s+)?rzut\s+ortogonaln\w*|'
    r'\bnie\s+jest\s+(?:to\s+)?(?:rzut\w*|projekcj\w*)\s+na'
)
_AXIS = re.compile(r'\bna\s+(?:os\s*([xy])\b|(pierwsza|druga)\s+os\b)')
_ACTION = re.compile(
    r'\ba\s*\(\s*x\s*,\s*y\s*\)\s*=\s*\(([^()]*)\)[^.;\n]*?'
    r'\ba\s*\(\s*a\s*\(\s*x\s*,\s*y\s*\)\s*\)\s*=\s*\(([^()]*)\)'
)

Matrix = tuple[tuple[Fraction, ...], ...]


def _diagonal_matrix(match: re.Match[str]) -> str:
    diagonal = [value.strip() for value in re.split('[,;]', match[1])]
    if not all(scalar(value) is not None for value in diagonal):
        return match[0]
    return '[' + ','.join('[' + ','.join(d if i == j else '0' for j in range(len(diagonal))) + ']'
                          for i, d in enumerate(diagonal)) + ']'


def _read_matrix(text: str, offset: int = 0) -> Matrix | None:
    raw = _BRACKETS.match(text, offset)
    if not raw:
        return None
    rows = tuple(tuple(scalar(item) for item in row.split(','))
                 for row in re.findall(r'\[([^\[\]]+)\]', raw[1]))
    if not all(len(row) == len(rows) and all(item is not None for item in row) for row in rows):
        return None
    return rows


def _linear_action(matrix: Matrix) -> str:
    components = []
    for row in matrix:
        terms = ''.join(f'{coefficient:+}{variable}' if abs(coefficient) != 1
                        else ('+' if coefficient > 0 else '-') + variable
                        for coefficient, variable in zip(row, 'xy') if coefficient)
        components.append(terms.removeprefix('+') or '0')
    return ','.join(components)


def _projection(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace('²', '^2').replace(r'\left', '').replace(r'\right', '')
    body = _TEX.sub(lambda m: '[' + ','.join('[' + row.replace('&', ',') + ']'
                                               for row in m[2].split(r'\\')) + ']', body)
    body = _DIAGONAL.sub(_diagonal_matrix, body)
    first = _EXAMPLE.search(body)
    if first:
        corrections = list(CORRECTION.finditer(body, first.end()))
        if corrections and _EXAMPLE.search(body, corrections[-1].end()):
            body = body[corrections[-1].end():]
            first = _EXAMPLE.search(body)
    geometric = bool(_NAMED_PROJECTION.search(body) or _REPEAT.search(body)) and not _WRONG_GEOMETRY.search(body)
    if not first:
        return geometric / 3, 'brak konkretnej macierzy'
    matrix = _read_matrix(body, first.end())
    if matrix is None:
        return 0.0, 'brak odczytywalnej macierzy kwadratowej'

    size = len(matrix)
    columns = tuple(zip(*matrix))
    squared = tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns) for row in matrix)
    identity = all(value == (i == j) for i, row in enumerate(matrix) for j, value in enumerate(row))
    valid = any(map(any, matrix)) and not identity and squared == matrix
    if not valid:
        return 0.0, 'macierz jest zerowa, jednostkowa lub nie spełnia A² = A'

    square = _SQUARE.search(body, first.end())
    example_end = body.find('\n\n', square.end()) if square else -1
    if square:
        computation = body[square.end():example_end if example_end != -1 else None]
        computation = re.split(r'\.(?=\s|$)', computation, maxsplit=1)[0]
        matrices = list(_BRACKETS.finditer(computation))
        if matrices:
            last = matrices[-1]
            remaining = computation[last.end():]
            verified = _read_matrix(computation, last.start()) == squared and not re.match(
                r'\s*=(?!\s*a\b)', remaining)
        else:
            verified = False
    else:
        verified = False
    action = _ACTION.search(body)
    if not verified and size == 2 and action:
        expected = _linear_action(matrix)
        verified = all(re.sub(r'\s+', '', value) == expected for value in action.groups())

    if _ORTHOGONAL.search(body) and matrix != columns:
        geometric = False
    axis = _AXIS.search(body)
    if axis and size == 2:
        image_axis = 0 if axis[1] == 'x' or axis[2] == 'pierwsza' else 1
        geometric = geometric and not any(matrix[1 - image_axis])
    return (valid + verified + geometric) / 3, f'przykład / sprawdzenie / rzut: {valid}, {verified}, {geometric}'

_T: list[Task] = [
    Task(key="mac-u-idempotentna-i-rzut", domain="macierze",
             level=6,
             title="Macierze: A² = A, a macierz nie jest zerowa ani jednostkowa (U)",
             prompt=(
                 "Macierz A spełnia A² = A i nie jest ani zerowa, ani jednostkowa. Student "
                 "twierdzi, że to niemożliwe, bo „równanie x² = x ma tylko rozwiązania 0 i 1”. "
                 "Podaj konkretny przykład takiej macierzy, sprawdź warunek i wyjaśnij, czym "
                 "taka macierz jest geometrycznie."
             ),
             max_tokens=1050,
              evaluator=_projection,
             solution=(
                 "Przykład: A = [[1, 0], [0, 0]] — macierz, która zostawia pierwszą współrzędną "
                 "i zeruje drugą. Sprawdzenie: A² = [[1·1 + 0·0, 1·0 + 0·0], [0·1 + 0·0, "
                 "0·0 + 0·0]] = [[1, 0], [0, 0]] = A, więc warunek zachodzi, a A nie jest ani "
                 "zerowa, ani jednostkowa. Rozumowanie studenta przenosi własność LICZB na "
                 "macierze: równanie x² = x ma w ciele skalarów tylko rozwiązania 0 i 1, ale w "
                 "pierścieniu macierzy istnieją DZIELNIKI ZERA (niezerowe macierze, których "
                 "iloczyn daje zero), więc wielomian może mieć więcej pierwiastków. Takie "
                 "macierze nazywa się IDEMPOTENTNYMI i geometrycznie są RZUTAMI: A² = A znaczy, "
                 "że rzutowanie dwa razy to to samo co raz — punkt już rzucony zostaje na "
                 "miejscu. Wartości własne takiej macierzy mogą być tylko 0 i 1 (bo λ² = λ), "
                 "ale to nie znaczy, że macierz jest diagonalna: powyższy przykład ma wartości "
                 "własne 1 i 0 i JEST diagonalny, natomiast [[1, 1], [0, 0]] też spełnia A² = A "
                 "i nie jest diagonalny — dowód idzie przez to, że A(1 − A) = 0, więc kolumny "
                 "I − A leżą w jądrze A. Wniosek: własność liczbowa nie przenosi się na "
                 "macierze bez sprawdzenia, czy w strukturze nie ma dzielników zera."
             ),
             expect="Np. [[1,0],[0,0]]: idempotentna, rzut na oś; wartości własne 0 i 1, ale "
                    "dzielniki zera pozwalają na nietrywialne rozwiązania.")
]


def fill() -> None:
    register(_T)

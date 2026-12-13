# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=macierze-h-sluch-wierszy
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
"""macierze-h-sluch-wierszy — Macierze: ślad a wyznacznik (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_WORDS = {'jeden': 1, 'jedna': 1, 'jednego': 1, 'dwa': 2, 'dwie': 2, 'dwoch': 2, 'trzy': 3, 'trzech': 3,
          'cztery': 4, 'czterech': 4, 'piec': 5, 'szesc': 6}
_N = r'(\d+|' + '|'.join(_WORDS) + r')'
_DOF = r'stopn\w*\s+swobod\w*'
_CLAIMS = re.compile(
    rf'\b{_N}\s+(?:niezalezn\w*\s+)?(?:{_DOF}|parametr\w*|liczb\w*|element\w*|wspolczynnik\w*|wpis\w*|wymiar\w*)'
    rf'|\b{_DOF}\b[^.;\n]{{0,30}}?(?:\bto\b|\bjest\b|\bwynosi\b|\bma\b|:|=)\s*{_N}\b')
# Liczba, która opisuje to, co zostaje po ustaleniu śladu i wyznacznika, a nie samą macierz.
_RESIDUAL = re.compile(r'pozosta\w*|zostaj\w*|zostanie|reszt\w*|woln\w*|zbior\w*|rodzin\w*|rozmaitos\w*|'
                       r'powierzchni\w*|odejm\w*|\d\s*[-−–]\s*\d\s*=|po\s+(?:ustaleni|narzuceni)\w*|warunk\w*|'
                       r'ogranicze\w*|rownan\w*|informacj\w*|slad\w*|wyznacznik\w*')
_ALTERNATIVE = re.compile(rf'^\s*(?:lub|albo|czy|ewentualnie|/)\s*{_N}\b')
_TWO_CONSTRAINTS = re.compile(
    r'\b(?:slad\w*|wyznacznik\w*)\b[^.;\n]{0,90}?\b(?:2|dwa|dwie|dwoch)\s+(?:niezalezn\w*\s+)?'
    r'(?:warunk\w*|ogranicze\w*|rownan\w*|parametr\w*|informacj\w*|liczb\w*|wielkos\w*|niezmienni\w*)'
    r'|\b(?:2|dwa|dwie|dwoch)\s+(?:warunk\w*|ogranicze\w*|rownan\w*)\b[^.;\n]{0,60}?\b(?:slad\w*|wyznacznik\w*)'
    r'|\b(?:slad\w*|wyznacznik\w*)\b[^.;\n]{0,90}?\b(?:wyznacza\w*|ustala\w*|okresla\w*|daj\w*|koduj\w*|zalez\w*)\b'
    r'[^.;\n]{0,40}?\b(?:wielomian\w*\s+charakterystyczn\w*|wartosc\w*\s+wlasn\w*|wartosci\s+wlasnych)'
    r'|\b(?:wielomian\w*\s+charakterystyczn\w*|wartosc\w*\s+wlasn\w*)\b[^.;\n]{0,60}?\b(?:slad\w*|wyznacznik\w*)'
    r'|\b(?:pozosta\w*|zostaj\w*)\s+(?:jeszcze\s+)?(?:2|dwa|dwie)\s+(?:' + _DOF + r'|parametr\w*|wymiar\w*)'
    r'|\bwymiar\w*\s+(?:\w+\s+){0,6}?(?:2|dwa)\b|\b4\s*[-−–]\s*2\s*=\s*2\b')
_UNIQUE = re.compile(r'\b(?:slad\w*|wyznacznik\w*)\b[^.;\n]{0,60}?\b(?:wyznaczaj\w*|okreslaj\w*|ustalaj\w*)\s+'
                     r'(?:\w+\s+)?(?:cal\w*\s+)?macierz\w*(?:\s+jednoznacznie)?(?!\s+tylko)')
_NEGATED = re.compile(r'\b(?:nie|ani)\s+(?:\w+\s+)?$')


def _number(token: str) -> int:
    return int(token) if token.isdigit() else _WORDS[token]


def _matrix_freedom(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: macierz 2×2 ma 4 stopnie swobody; 0,5: ślad i wyznacznik to dwa warunki, zostają 2 parametry."""
    body = fold_diacritics(presentation_text(text)).casefold().replace('×', 'x')
    own: list[int] = []
    residual_wrong: list[int] = []
    alternative = False
    for m in _CLAIMS.finditer(body):
        token = next(g for g in m.groups() if g)
        value = _number(token)
        start = body.rfind('.', 0, m.start()) + 1
        context = body[max(start, m.start() - 60):m.start()] + ' ' + m.group(0)
        if _RESIDUAL.search(context) and value != 4:
            if value != 2:
                residual_wrong.append(value)
            continue
        if value == 2 and re.search(r'\b(?:slad|wyznacznik)', context):
            continue
        if value != 4 and 'swobod' not in m.group(0):
            continue  # „2 liczby” bez „stopni swobody” nie przeczy liczbie 4
        own.append(value)
        alternative |= bool(_ALTERNATIVE.search(body[m.end():m.end() + 12]))
    freedom = 0.5 if own and set(own) == {4} and not alternative else 0.0
    unique = [m for m in _UNIQUE.finditer(body)
              if not _NEGATED.search(body[max(0, m.start() - 12):m.start()])
              and not re.search(r'\bnie\b', m.group(0))]
    explanation = 0.5 if _TWO_CONSTRAINTS.search(body) and not unique and not residual_wrong else 0.0
    notes = [f'stopnie swobody: {own or "brak"}' + (' z alternatywą' if alternative else ''),
             'wyjaśnienie: ' + ('ok' if explanation else
                                ('ślad i wyznacznik rzekomo wyznaczają macierz' if unique else
                                 (f'zostaje {residual_wrong[0]}' if residual_wrong else 'brak dwóch warunków')))]
    return freedom + explanation, ' | '.join(notes)

_T: list[Task] = [
    Task(key='macierze-h-sluch-wierszy', domain='macierze', level=4, tags=["edge"],
             title='Macierze: ślad a wyznacznik (H)',
             prompt='Dwie macierze 2×2 mają ten sam wyznacznik i ten sam ślad, a mimo to są różne. Co odróżnia je wymiarowo i ile stopni swobody ma macierz 2×2?',
             max_tokens=900,
             evaluator=_matrix_freedom,
             solution='Macierz 2×2 ma CZTERY niezależne liczby. Ślad (suma elementów na przekątnej) i wyznacznik to tylko DWIE informacje — więc WYSTARCZAJĄ jedynie do WIELOMIANU CHARAKTERYSTYCZNEGO λ² − (ślad)λ + (wyznacznik), czyli do wartości własnych. Nie opisują pełnej macierzy: można zmienić elementy poza przekątną (zachowując sumę i iloczyn) i dostać inną macierz o tych samych wartościach własnych — a więc także o tym samym śladzie i wyznaczniku. Przykład: [[1, 0], [0, 2]] i [[1, 1], [0, 2]] mają ślad 3 i wyznacznik 2, ale nie są równe. Ślad i wyznacznik NIE WYSTARCZAJĄ do identyfikacji macierzy — potrzeba wszystkich czterech elementów (albo dwóch wartości własnych i dwóch wektorów własnych).',
             expect="""Macierz 2×2 ma cztery stopnie swobody; ślad i wyznacznik (dwa parametry) dają tylko wielomian charakterystyczny — nie wystarczają do odróżnienia macierzy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: suma elementów na przekątnej, suma elementow na przekatnej, iloczyn, dwie informacje.""")
]


def fill() -> None:
    register(_T)

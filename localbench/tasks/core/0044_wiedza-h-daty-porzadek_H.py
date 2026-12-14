# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-h-daty-porzadek
# verifier_kind=consistency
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
"""wiedza-h-daty-porzadek — Wiedza: kolejność wydarzeń (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Wydarzenie: wzorzec nazwy, rok (druk: data podana w poleceniu), wiek.
_EVENTS = {
    'druk': (re.compile(r'\b(?:druk|gutenberg)\w*'), 1440, 15),
    'konstantynopol': (re.compile(r'\bkonstantynopol\w*'), 1453, 15),
    'kolumb': (re.compile(r'\b(?:kolumb|ameryk)\w*'), 1492, 15),
    'rewolucja': (re.compile(r'\brewolucj\w*'), 1789, 18),
}
_CHRONOLOGY = ('druk', 'konstantynopol', 'kolumb', 'rewolucja')
_CHUNK_END = re.compile(r'\n|;|→|->|⇒|\u2192')
_YEAR = re.compile(r'(?<![\d.,])(1\d{3})(?![\d.,]\d)')
_ROMAN = {'xiii': 13, 'xiv': 14, 'xv': 15, 'xvi': 16, 'xvii': 17, 'xviii': 18, 'xix': 19}
_CENTURY = re.compile(
    r'\b(xiii|xiv|xv|xvi|xvii|xviii|xix)\b|\b(1[3-9])\s*\.?\s*(?:w\b|wiek\w*|stuleci\w*)|'
    r'\b(trzynast|czternast|pietnast|szesnast|siedemnast|osiemnast|dziewietnast)\w*\s+(?:wiek|stuleci)'
)
_WORDS = {'trzynast': 13, 'czternast': 14, 'pietnast': 15, 'szesnast': 16, 'siedemnast': 17,
          'osiemnast': 18, 'dziewietnast': 19}
_PAIR_CUE = re.compile(r'\bnajbliz\w*|\bnajmniej\s+czasu|\bnajmniejsz\w*\s+(?:odstep|roznic|odleglos)\w*|'
                       r'\bnajkrotsz\w*\s+(?:odstep|okres|czas)\w*')


def _mentions(text: str) -> list[tuple[int, str]]:
    found = [(m.start(), name) for name, (pattern, _, _) in _EVENTS.items() for m in pattern.finditer(text)]
    return sorted(found)


def _century(segment: str) -> int | None:
    match = _CENTURY.search(segment)
    if not match:
        return None
    if match[1]:
        return _ROMAN[match[1]]
    return int(match[2]) if match[2] else _WORDS[match[3]]


def _dated(body: str) -> dict[str, tuple[int, int, int | None]]:
    """Pierwsza wzmianka każdego wydarzenia z rokiem: pozycja, rok, wiek z tego samego fragmentu."""
    dated: dict[str, tuple[int, int, int | None]] = {}
    start = 0
    for end in [m.start() for m in _CHUNK_END.finditer(body)] + [len(body)]:
        chunk, offset = body[start:end], start
        start = end + 1
        mentions = []
        for position, name in _mentions(chunk):
            if not mentions or mentions[-1][1] != name:
                mentions.append((position, name))
        for i, (position, name) in enumerate(mentions):
            # Fragment od wzmianki do następnego wydarzenia; pierwszy obejmuje też rok przed nazwą.
            begin = 0 if i == 0 else position
            segment = chunk[begin:mentions[i + 1][0] if i + 1 < len(mentions) else len(chunk)]
            year = _YEAR.search(segment)
            if year and name not in dated:
                dated[name] = (offset + position, int(year[1]), _century(segment))
    return dated


def _chronology(text: str, _ref: str = '') -> tuple[float, str]:
    """Kolejność 0,5; rok i wiek każdego z czterech wydarzeń 0,25; para druk–Konstantynopol 0,25."""
    body = fold_diacritics(presentation_text(text)).casefold()
    dated = _dated(body)
    if len(dated) == 4:
        sequence = sorted(dated, key=lambda name: dated[name][0])
        years = [dated[name][1] for name in sequence]
        ordered = tuple(sequence) == _CHRONOLOGY and years == sorted(years)
    else:
        first: dict[str, int] = {}
        for position, name in _mentions(body):
            first.setdefault(name, position)
        ordered = len(first) == 4 and tuple(sorted(first, key=first.__getitem__)) == _CHRONOLOGY
    dates = len(dated) == 4 and all(dated[name][1:] == (year, century)
                                    for name, (_, year, century) in _EVENTS.items())
    pair = False
    if cue := _PAIR_CUE.search(body):
        lines = body[cue.end():].split('\n')
        window = lines[0] if len({n for _, n in _mentions(lines[0])}) >= 2 else '\n'.join(lines[:2])
        named = []
        for _, name in _mentions(window):
            if name not in named:
                named.append(name)
        pair = set(named[:2]) == {'druk', 'konstantynopol'}
    score = 0.5 * ordered + 0.25 * dates + 0.25 * pair
    return score, f'kolejność={ordered}; lata i wieki={dates}; para druk–Konstantynopol={pair}; daty={dated}'


_T: list[Task] = [
    Task(key="wiedza-h-daty-porzadek", domain="wiedza", level=4, tags=["edge", "statyczna"],
             title="Wiedza: kolejność wydarzeń (hard)",
             prompt=(
                 'Uporządkuj chronologicznie cztery wydarzenia: upadek Konstantynopola, odkrycie Ameryki, wynalezienie druku, rewolucja francuska. Podaj rok i wiek każdego z nich oraz wskaż, które dwa dzieli najmniej czasu.'
             ),
             max_tokens=500,
             evaluator=_chronology,
             solution='Kolejność: wynalezienie DRUKU (Gutenberg, ok. 1440–1455, XV wiek), upadek KONSTANTYNOPOLA (1453, XV wiek), odkrycie AMERYKI (1492, XV wiek), REWOLUCJA FRANCUSKA (1789, XVIII wiek). Najwcześniej druk, więc druku i upadku Konstantynopola nie należy mylić. Najmniej czasu dzieli upadek Konstantynopola (1453) i odkrycie Ameryki (1492) — to zaledwie kilkadziesiąt lat w obrębie tego samego XV wieku.',
             expect="druk (~1440) → 1453 → 1492 → 1789. Druk przed upadkiem Konstantynopola.")
]


def fill() -> None:
    register(_T)

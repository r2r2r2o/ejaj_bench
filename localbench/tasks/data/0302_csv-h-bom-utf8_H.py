# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-h-bom-utf8
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""csv-h-bom-utf8 — CSV: BOM w pierwszej kolumnie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_MARK = r'(?:\bbom\b|\bbyte order mark\b|\bu\+feff\b|\\ufeff(?![\da-f])|\bef[\s-]+bb[\s-]+bf\b|\ufeff)'
_START = re.compile(r'\b(?:pocz[ae]\w*|zaczyna\w*|poprzedz\w*|na wstepie|przed naglow\w*)\b')
_IN_FILE = re.compile(r'\b(?:w pliku|plik zawiera|plik ma|dopis\w* (?:przez|go)|dodal\w*|dodaje)\b')
_HEADER = re.compile(r'\b(?:naglow\w*|nazw\w* (?:pierwszej )?kolumn\w*|pierwsz\w* (?:pole|kolumn\w*))\b')
_ATTACHED = re.compile(r'\b(?:zostaj\w*|pozostaj\w*|dolacz\w*|doklej\w*|przylep\w*|prefiks\w*|czesci\w*|traf\w*|wchodzi)\b')
_EXAMPLE = re.compile(r'(?:\\ufeff|\ufeff)id\b')
_SIG = re.compile(r'\butf-?8[- ]sig\b')
_USE = re.compile(r'\b(?:encoding\s*=|odczy\w*|czyta\w*|wczy\w*|dekod\w*|read_csv|open\(|uzy\w*|ustaw\w*)')
_WRITING = re.compile(r'\b(?:zapisz|zapisu|zapisac|eksportuj|to_csv)\b')
_NEGATION = re.compile(r'\bnie\s+(?:uzy\w*|czyta\w*|wczyt\w*|odczyt\w*|dekod\w*|stosuj\w*)\b')
_REMOVE = re.compile(r'\b(?:usun\w*|pomin\w*|odetnij|obci\w*|removeprefix|lstrip)\b')
_ONE_COLUMN = re.compile(r'\b(?:cal\w* naglow\w*|wszystk\w* naglow\w*)[^.!?\n]*\bjedn\w* (?:pole|kolumn\w*)\b')
_SET_SEMICOLON = re.compile(r'\bsep\s*=\s*[\'"];[\'"]|\b(?:ustaw|uzyj|wczytaj)\b[^.!?\n]*\bsrednik\w*')
_SPACE = re.compile(r'\b(?:spacj\w*|bial\w* znak\w*)\b')
_ID_WITH_SPACE = re.compile(r'(?:\bid[ \t]+[\'”"]|[\'„"][ \t]+id\b)[^.!?\n]{0,20}\bzamiast\b')
_REFERENCE = (
    'Plik zaczyna się od znacznika UTF-8 BOM. Dekoder zwykłego UTF-8 zostawia U+FEFF w nazwie '
    r'pierwszej kolumny (`\ufeffid` zamiast `id`). Odczytaj plik z `encoding="utf-8-sig"`. '
    'Można też usunąć znacznik z początku pliku lub nazwy nagłówka.'
)


def _csv_bom(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    cause = mechanism = fix = False
    for clause in re.split(r'[;\n!?]|\.(?=\s|$)', body):
        marker = bool(re.search(_MARK, clause))
        removal = _REMOVE.search(clause)
        cause |= marker and not removal and bool(_IN_FILE.search(clause) or _START.search(clause))
        mechanism |= bool(_EXAMPLE.search(clause) or (
            (marker or (cause and re.search(r'\b(?:znak|znacznik)\b', clause)))
            and _HEADER.search(clause) and _ATTACHED.search(clause)
        ))
        fix |= bool(not _NEGATION.search(clause) and (
            (_SIG.search(clause) and _USE.search(clause) and not _WRITING.search(clause))
            or (marker and removal and (_HEADER.search(clause) or _START.search(clause)))
        ))
    delimiter = (
        bool(re.search(r'\bsrednik\w*\b', body) and re.search(r'\bprzecin\w*\b', body)),
        bool(_ONE_COLUMN.search(body)),
        bool(_SET_SEMICOLON.search(body)),
    )
    whitespace = (
        bool(_HEADER.search(body) and re.search(r'\b(?:koncow\w*|poczatkow\w*|dodatkow\w*) ' + _SPACE.pattern, body)),
        bool(_ID_WITH_SPACE.search(text.casefold().replace('`', '"'))),
        bool(re.search(r'\bcolumns\.str\.strip\(', body)
             or (_SPACE.search(body) and _HEADER.search(body) and _REMOVE.search(body))),
    )
    diagnosis, criteria = max(
        [('BOM', (cause, mechanism, fix)), ('separator', delimiter), ('spacje w nagłówku', whitespace)],
        key=lambda item: sum(item[1]),
    )
    return sum(criteria) / 3, f'{diagnosis}: przyczyna, mechanizm, poprawka = {criteria}'

# Grupy z rubryki sprzed przepisania (18750d0): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_csv_bom.requires = [  # type: ignore[attr-defined]
    ["bom", "byte order mark", "feff"],
    ["pierwsz", "nagłówek", "naglowek", "pierwszej kolumn"],
    ["utf-8-sig", "utf8-sig", "utf-8 sig", "encoding"],
    ["niewidocz", "ukryty", "nie drukuje", "zero width", "nie widac", "nie widać"],
]

_T: list[Task] = [
    Task(key="csv-h-bom-utf8", domain="csv", level=4, tags=["edge", "statyczna"],
             title="CSV: BOM w pierwszej kolumnie (hard)",
             prompt=(
                 "Plik CSV zapisany w Excelu otwiera się w Twoim skrypcie, ale pierwsza kolumna "
                 "nazywa się inaczej niż w nagłówku kodu i żadne `df['id']` nie działa. "
                 "Podaj przyczynę, mechanizm i poprawkę."
             ),
             max_tokens=900,
              evaluator=_csv_bom, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

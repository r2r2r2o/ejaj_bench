# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-h-newline-w-polu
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
"""csv-h-newline-w-polu — CSV: nowa linia wewnątrz pola (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_QUOTE = re.compile(r'\b(?:cudzyslow\w*|cytowan\w*|zacytowan\w*|quot\w*)\b')
_NEWLINE = re.compile(r'\b(?:now\w+ lini\w*|koniec (?:wiersza|linii)|wielowiersz\w*|newline|line break|lf|crlf)\b')
_DATA = re.compile(
    r'\b(?:czesci\w* (?:pola|wartosci|danych)|element\w* (?:pola|wartosci)|jest danymi|w (?:srodku |wewnatrz )?polu|'
    r'wewnatrz (?:cytowan\w* )?pola|moze zawierac|nie konczy rekordu|nie jest koncem rekordu|'
    r'nie traktowac [^.;\n]{0,40} jako konca rekordu)\b'
)
_PHYSICAL = re.compile(r'\bwc\s+-l\b[^.!?\n]{0,80}\b(?:fizyczn\w*|rekord\w*|znaki nowej linii)\b')
_QUOTED_FIELD = re.compile(r'\b(?:pol\w*[^.;!?]{0,40}ujm\w*|ujm\w*[^.;!?]{0,40}pol\w*)\b')
_BAD_REASON = re.compile(r'\bnie (?:pozwal\w* na|moze zawierac) now\w+ lini\w*\b')
_LIBRARY = re.compile(
    r'\b(?:csv\.(?:dict)?reader|(?:pandas|pd)\.read_csv|(?:bibliotek\w*|parser\w*) '
    r'(?:csv|swiadom\w* cudzyslow\w*|obslugujac\w* cudzyslow\w*))\b'
)
_USE = re.compile(r'\b(?:uzy\w*|przekaz\w*|wczyt\w*|czyta\w*|pars\w*|odczy\w*|zastosuj|bibliotek\w*)\b')
_BOUNDARY = re.compile(
    r'\b(?:konczyc|zakoncz\w*|dziel\w*|rozdziel\w*)\s+(?:rekord\w*\s+)?(?:dopiero\s+|tylko\s+)?poza cudzyslow\w*\b'
)
_SPLIT = re.compile(r'\bsplitlines\b|\bsplit\s*\(\s*[\'"]\\[rn]|dziel\w* [^.;\n]{0,25}\b(?:lini\w*|wiersz\w*)\b')
_AVOID = re.compile(r'\b(?:nie|bez|zamiast|unik\w*)\b[^.;\n]{0,65}$')
_REJECT_SPLIT = re.compile(r'\b(?:nie\s+(?:wystarcz\w*|dzial\w*)|jest (?:bled\w*|niewystarcz\w*)|zawodzi)\b')
_REFERENCE = (
    'W polu w cudzysłowie nowa linia jest częścią wartości i nie kończy rekordu. '
    '`wc -l` liczy fizyczne linie, nie rekordy CSV. Czytaj strumień parserem CSV, '
    'np. przekaż plik otwarty z `newline=""` do `csv.reader`, bez wstępnego dzielenia na linie.'
)


def _csv_newline(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = re.split(r'[;!?\n]|\.(?=\s|$)', body)
    reason = any(
        _QUOTE.search(clause) and _NEWLINE.search(clause) and (
            _DATA.search(clause) or _QUOTED_FIELD.search(clause) or _PHYSICAL.search(clause)
        )
        for clause in clauses
    ) and not _BAD_REASON.search(body)
    wrong_split = any(
        not _AVOID.search(clause[:split.start()]) and not _REJECT_SPLIT.search(clause[split.end():])
        for clause in clauses
        for split in _SPLIT.finditer(clause)
    )
    fix = not wrong_split and (
        bool(_BOUNDARY.search(body))
        or any(_LIBRARY.search(clause) and _USE.search(clause) for clause in clauses)
    )
    return (bool(reason) + fix) / 2, f'nowa linia w wartości: {bool(reason)}; poprawne parsowanie: {fix}'

# Grupy z rubryki sprzed przepisania (18750d0): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_csv_newline.requires = [  # type: ignore[attr-defined]
    ["cudzysłow", "cudzyslow", "quote"],
    ["nowej linii", "nowa linia", "newline", "wielowiersz", "wielu linii"],
    ["rfc 4180", "rfc4180", "standard", "specyfikacj"],
    ["splitlines", "split('\\n')", "split \"\\n\"", "linia po linii", "nie dzielic", "nie dzieli"],
]

_T: list[Task] = [
    Task(key="csv-h-newline-w-polu", domain="csv", level=4, tags=["edge", "statyczna"],
             title="CSV: nowa linia wewnątrz pola (hard)",
             prompt=(
                 "Pole zawiera znak nowej linii (np. adres w dwóch wierszach). Plik ma poprawny "
                 "rekord, ale `wc -l` pokazuje więcej linii, a naiwny parser gubi wiersze. "
                 "Wyjaśnij, jak to działa i co trzeba zrobić."
             ),
             max_tokens=900,
              evaluator=_csv_newline, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

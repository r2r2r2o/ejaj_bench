# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-sudoku
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""log-sudoku — Logika: uzupełnij Sudoku

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_LABEL = re.compile(r'\bsuma\s*[:=]\s*([+-]?\d{1,6}(?:[.,]\d{1,6})?)')
_PROSE = re.compile(r'\bsuma\b[^.;\n]{0,60}?\bbrakuj\w*[^.;\n]{0,40}?(?:\bwynosi|\bto|\bjest|=)\s*'
                    r'([+-]?\d{1,6}(?:[.,]\d{1,6})?)')


def _sudoku(text: str, _ref: str = '') -> tuple[float, str]:
    """Wynik z deklaracji `Suma: N`; każda deklaracja musi dawać 24, bez alternatyw."""
    body = fold_diacritics(presentation_text(text)).casefold()
    matches = list(_LABEL.finditer(body)) or list(_PROSE.finditer(body))
    values = []
    for match in matches:
        after = body[match.end():match.end() + 12]
        values.append(None if re.match(r'\s*(?:lub|albo|czy|or)\b', after) else scalar(match[1]))
    ok = bool(values) and all(value == 24 for value in values)
    return float(ok), f'oczekiwano „Suma: 24”, zadeklarowano {values}'


_T: list[Task] = [
    Task(key="log-sudoku", domain="logika", level=3, lang="pl",
         title="Logika: uzupełnij Sudoku",
         prompt=("Wiersz Sudoku ma już wpisane 1, 2, 3, 4, 5 i 6 (w dowolnych kolumnach). Ile wynosi suma "
                 "trzech brakujących cyfr w tym wierszu? Format: `Suma: <liczba>`."),
         max_tokens=300,
         evaluator=_sudoku,
         expect="Suma: 24 — brakuje 7, 8, 9 (45 − 21 = 24).")
]


def fill() -> None:
    register(_T)

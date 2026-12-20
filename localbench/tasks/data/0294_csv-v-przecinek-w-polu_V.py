# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-v-przecinek-w-polu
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
"""csv-v-przecinek-w-polu — CSV: przecinek w polu i rozjazd kolumn (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import csv
import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_COMMA_DELIMITER = re.compile(
    r'\bprzecin\w*\b[^.;\n]{0,80}\b(?:separator\w*|rozdziel\w*|dzieli\w*|oddziel\w*|granica pol)\b'
    r'|\b(?:dzieli\w*|rozdziel\w*|oddziel\w*|separuj\w*)\b[^.;\n]{0,55}\b(?:po przecink\w*|przecinkami)\b'
    r'|\bseparator\w*\s*(?:[:(–—-]|(?:to|jest)\b)\s*przecin\w*\b'
)
_WRONG_DELIMITER = re.compile(r'\b(?:dzieli\w*|rozdziel\w*)\s+po spacj\w*\b|\bprzecinek nie jest separatorem\b')
_ROW = re.compile(r'(?:^|:)\s*((?:"7"|7),[^\n]+)$')
_FIELDS = ['7', 'Ala', 'miła,spokojna']
_REFERENCE = (
    'W niecytowanym opisie przecinek rozdziela „miła” i „spokojna” na dwa pola, '
    'więc są cztery pola mimo trzech nazw w nagłówku. Poprawny wiersz: `7,Ala,"miła,spokojna"`.'
)


def _comma_in_csv(text: str, _ref: str = '') -> tuple[float, str]:
    plain = presentation_text(text)
    candidates = re.findall(r'`([^`\n]+)`', text)
    candidates.extend(match[1] for line in plain.splitlines() if (match := _ROW.search(line)))
    row_ok = False
    for candidate in candidates:
        try:
            row_ok |= next(csv.reader([candidate], strict=True), []) == _FIELDS
        except csv.Error:
            continue
    body = fold_diacritics(plain).casefold()
    reason = bool(_COMMA_DELIMITER.search(body) and not _WRONG_DELIMITER.search(body))
    return (row_ok + reason) / 2, f'trzy pola CSV: {row_ok}; wyjaśnienie separatora: {reason}'

# Grupy z rubryki sprzed przepisania (d4f61dc): narzędzia audytu i test_0742
# czytają `requires`; ocena ich nie używa.
_comma_in_csv.requires = [  # type: ignore[attr-defined]
    ["4 kolumn", "cztery kolumn", "4 pól", "cztery pola"],
    ["rozdziel", "separator", "przecinek jest separatorem", "dzieli"],
    ["w cudzysłow", "w cudzyslow", "zacytow", "ujm"],
    ["\"miła,spokojna\"", "mil,spokojna", "w cudzysłowie", "w cudzyslowie"],
    ["nie jest błęd", "parser ma rację", "poprawnie", "to nie błąd parsera"],
]

_T: list[Task] = [
    Task(key="csv-v-przecinek-w-polu", domain="csv", level=5, tags=["statyczna"],
             title="CSV: przecinek w polu i rozjazd kolumn (very hard)",
             prompt=(
                 "Plik ma nagłówek `id,nazwa,opis` (3 kolumny). Wiersz danych wygląda tak:\n"
                 "`7,Ala,miła,spokojna`\n"
                 "Wyjaśnij, dlaczego parser widzi cztery pola mimo trzech kolumn w nagłówku. "
                 "Podaj, jak powinien wyglądać poprawny zapis."
             ),
             max_tokens=550,
              evaluator=_comma_in_csv, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

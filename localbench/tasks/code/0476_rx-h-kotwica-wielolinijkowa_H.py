# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-h-kotwica-wielolinijkowa
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-h-kotwica-wielolinijkowa — Regex: kotwice w tekście wielolinijkowym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_MULTILINE = re.compile(
    r'\b(?:multi[- ]?line|wielolinijkow\w*|wieloliniow\w*|wielowierszow\w*|re\.m)\b'
    r'|\(\?m\)|/m\b|\b(?:flag\w*|opcj\w*|tryb\w*)\s*[:=]?\s*[-„"]?m\b'
)
_LINE_START = re.compile(
    r'\bpoczat(?:ek|ku|ki|kow)\s+(?:(?:kazd\w*|poszczegoln\w*)\s+)?(?:lini\w*|wiersz\w*)\b'
    r'|\b(?:kazd\w*|poszczegoln\w*)\s+(?:lini\w*|wiersz\w*)\b'
    r'|\b(?:po|przy)\s+(?:(?:kazd\w*|bezposrednio|znaku)\s+)*(?:nowej\s+linii|\\n)'
    r'|\b(?:po|przy)\s+\\n'
)
_DENIED_MULTILINE = re.compile(
    rf'\bnie\s+(?:wlacz\w*|uzyw\w*|uzyj|ustaw\w*)\s+(?:(?:trybu|flagi|opcji)\s+)?(?:{_MULTILINE.pattern})'
)
_WRONG_FLAG = r'\b(?:dotall|singleline|re\.s)\b|\(\?s\)|\bflage\s+s\b'
_WRONG_RECOMMENDATION = re.compile(
    rf'(?<!nie )\b(?:wlacz\w*|uzyj|ustaw\w*)\s+(?:(?:tryb\w*|flag\w*|opcj\w*)\s+)?(?:{_WRONG_FLAG})'
    rf'|(?:{_MULTILINE.pattern})\s+(?:lub|albo|czy)\s+(?:{_WRONG_FLAG})'
)
_WRONG_EFFECT = re.compile(
    r'\b(?:nadal|wciaz)\s+(?:\w+\s+){0,3}(?:tylko|wylacznie)\s+na\s+poczatku\s+(?:pliku|tekstu)'
    r'|(?:multi[- ]?line|wielolini\w*)\b[^.;\n]{0,40}\b(?:zmienia|dotyczy)\s+(?:tylko\s+)?kropk\w*'
)


def _multiline_anchor(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    if _DENIED_MULTILINE.search(body) or _WRONG_RECOMMENDATION.search(body) or _WRONG_EFFECT.search(body):
        return 0.0, 'błędna flaga lub działanie kotwicy'
    flag = bool(_MULTILINE.search(body))
    start = bool(_LINE_START.search(body))
    return (flag + start) / 2, f'tryb wieloliniowy={flag}, początek każdej linii={start}'

_T: list[Task] = [
    Task(key="rx-h-kotwica-wielolinijkowa", domain="regex", level=4, tags=["edge", "statyczna"],
             title="Regex: kotwice w tekście wielolinijkowym",
             prompt=(
                 "Wzorzec z kotwicą początku działa na jednej linii, a na całym pliku dopasowuje "
                 "tylko pierwszy fragment. Wyjaśnij, co trzeba włączyć."
             ),
             max_tokens=1000,
              evaluator=_multiline_anchor,
             solution=(
                 "Kotwica początku i końca odnosi się domyślnie do CAŁEGO tekstu, nie do każdej "
                 "linii — dlatego dopasowanie wypada raz. Trzeba włączyć tryb WIELOLINIJKOWY "
                 "(flaga `m`), wtedy kotwice działają przy każdym znaku NOWEJ LINII. Osobna flaga "
                 "`s` (dotall/singleline) zmienia znaczenie kropki, żeby obejmowała również "
                 "przejścia do nowej linii — to druga, często mylona opcja. Nazwy flag bywają "
                 "odwrócone między językami, więc warto sprawdzić dokumentację konkretnej "
                 "biblioteki."
             ),
             expect="Flaga m (multiline, tryb wielolinijkowy): kotwice ^ i $ dopasowują się przy każdej nowej linii; flaga s (opcja dotall) zmienia kropkę.")
]


def fill() -> None:
    register(_T)

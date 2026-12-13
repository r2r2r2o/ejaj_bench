# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-mediana-3
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=7902699be42c8a8e
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""basic-mediana-3 — Statystyka: mediana (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from fractions import Fraction

from localbench.answer_fields import presentation_text
from localbench.tasks._internal.ext import has_num
from localbench.util import fold_diacritics

_BASE = has_num(7, 1e-9, ["mediana", "7"])
_LABEL = re.compile(r'\bmediana\s*(?:[:=]|\bwynosi\b|\bto\b|\bjest\b)')
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b')
_SIMPLE = re.compile(r'\s*([+-]?\d+(?:[.,]\d+)?)\s*$')


def _median(text: str, _ref: str = '') -> tuple[float, str]:
    """Liczba przy ostatniej etykiecie „Mediana:”; każdy prosty człon jej łańcucha musi dać 7."""
    body = fold_diacritics(presentation_text(text)).casefold()
    labels = list(_LABEL.finditer(body))
    if labels:
        line = body[labels[-1].end():].split('\n', 1)[0]
    elif '\n' not in body.strip():
        line = body
    else:
        return 0.0, 'brak etykiety „Mediana:”'
    # Dopisek w nawiasie („7 (nie 7,5)”, „(5 + 9) / 2”) nie jest wynikiem.
    line = re.sub(r'\([^()]*\)', ' ', re.split(r'\.(?!\d)|;', line, maxsplit=1)[0])
    if _ALTERNATIVE.search(line) or re.search(r'\bnie\b', line):
        return 0.0, 'alternatywa albo zaprzeczenie przy wyniku'
    values = [Fraction(m.group(1).replace(',', '.')) for m in map(_SIMPLE.match, re.split(r'=|≈', line)) if m]
    if not values:
        return 0.0, 'brak liczby przy etykiecie „Mediana:”'
    if any(v != 7 for v in values):
        return 0.0, f'mediana {float(values[-1]):g}, oczekiwano 7'
    return 1.0, 'Mediana: 7'


for _attr in ('expected', 'kind', 'tolerance'):  # kontrakt v3 czyta te atrybuty
    setattr(_median, _attr, getattr(_BASE, _attr))

_T: list[Task] = [
    Task(key="basic-mediana-3", domain="statystyka", level=1, lang="pl", title="Statystyka: mediana (banalne)",
         # 4 elementy, nie 3: przy nieparzystej liczbie elementów mediana ZAWSZE jest jedną
         # z liczb podanych w treści, więc odpowiedź byłaby widoczna bez liczenia.
         prompt="Mediana zbioru 2, 5, 9, 14 wynosi? Format: `Mediana: <liczba>`.",
         max_tokens=150, evaluator=_median, expect="Mediana: 7.")
]


def fill() -> None:
    register(_T)

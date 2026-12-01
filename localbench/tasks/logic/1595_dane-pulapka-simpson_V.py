# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-pulapka-simpson
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""dane-pulapka-simpson — Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import agreed, labelled_values, presentation_text
from localbench.util import fold_diacritics
import re


def _simpson(text: str, _ref: str = '') -> tuple[float, str]:
    fields = labelled_values(text, ('lagodni', 'ciezcy', 'lacznie', 'simpson'))
    def winner(value):
        split = re.fullmatch(r'([xy])(?:\s*[-–—]\s*.+)?', value)
        return split[1] if split else None
    wins = [agreed(fields.get(k, []), winner) == v
            for k, v in (('lagodni', 'x'), ('ciezcy', 'y'), ('lacznie', 'y'))]
    verdict = agreed(fields.get('simpson', []), lambda v: re.split(r'[\s,–—-]+', v, maxsplit=1)[0])
    body = fold_diacritics(presentation_text(text).lower())
    why = bool(re.search(r'(?:warstw\w*|grup\w*)[^.\n]{0,80}(?:przeciwn|rozne metod|roznych kierunk)|'
                         r'przeciwn\w*\s+kierunk|(?:brak|nie ma)\s+wspolnego\s+trendu', body))
    result = (sum(wins) + int(verdict == 'nie' and why)) / 4
    # A wrong winner or false conclusion is not rescued by other fields.
    return (result if all(wins) and verdict == 'nie' else min(result, 0.5)), f'zwycięzcy={wins}, Simpson={verdict}, powód={why}'

_T: list[Task] = [
    Task(key="dane-pulapka-simpson", domain="dane", level=5,
             title="Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)",
             prompt=("Leczenie X vs Y, dwóch grup pacjentów:\n"
                     "• Łagodni: X 90/100 wyzdrowień, Y 80/100.\n"
                     "• Ciężcy: X 10/100, Y 30/100.\n"
                     "Łącznie X ma 100/200, Y ma 110/200. Które leczenie wygrywa w każdej "
                     "warstwie osobno, a które w podsumowaniu? Podaj `Łagodni: <metoda>`, "
                     "`Ciężcy: <metoda>` i `Łącznie: <metoda>` w osobnych wierszach. "
                     "Zakończ `Simpson: <tak/nie>` z krótkim uzasadnieniem."),
             max_tokens=550,
             evaluator=_simpson,
             expect="Łagodni: X\nCiężcy: Y\nŁącznie: Y\nSimpson: nie — w warstwach wygrywają różne metody.",
             solution="Łagodni: X\nCiężcy: Y\nŁącznie: Y\nSimpson: nie — warstwy mają przeciwne kierunki, "
                      "więc agregacja nie odwraca wspólnego trendu.")
]


def fill() -> None:
    register(_T)

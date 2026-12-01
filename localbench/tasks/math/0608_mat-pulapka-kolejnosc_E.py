# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-kolejnosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""mat-pulapka-kolejnosc — Edge case: kolejność działań

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import agreed, labelled_values, scalar
from localbench.util import fold_diacritics
import re

def _ambiguous(text: str) -> tuple[float, str]:
    fields = labelled_values(text, ('wynik',))
    value = agreed(fields.get('wynik', []), lambda s: scalar(re.split(r'\s+[—–]\s+', s, maxsplit=1)[0]))
    if value != 9:
        return 0.0, 'brak jednoznacznego wyniku 9 w polu Wynik'
    body = fold_diacritics(text.lower())
    left = re.search(r'od lewej|lewostron|lewoasocjac|\(6\s*[÷/]\s*2\)', body)
    grouped = re.search(r'mianownik|nawias|jedna calosc|6\s*[÷/]\s*\(2', body)
    return (1.0 if left and grouped else 0.5), f'wynik=9, od lewej={bool(left)}, grupowanie={bool(grouped)}'

_T: list[Task] = [
    Task(key="mat-pulapka-kolejnosc", domain="matematyka", level=2, lang="pl", tags=["edge"],
         title="Edge case: kolejność działań",
         prompt=("Oblicz 6 ÷ 2(1 + 2), przyjmując tę samą kolejność mnożenia i dzielenia oraz "
                 "obliczanie ich od lewej. Wyjaśnij, jak zgrupowanie całego 2(1 + 2) w mianowniku "
                 "zmienia interpretację. Format: `Wynik: <liczba>` + jedno zdanie."),
         solution="Wynik: 9. Licząc od lewej, otrzymujemy (6÷2)·3, ale po objęciu całego mianownika "
                  "nawiasem mamy 6÷(2·3) = 1.",
         max_tokens=300,
         evaluator=lambda t, _=(""): _ambiguous(t),
         expect="Wynik: 9 — mnożenie i dzielenie wg kolejności od lewej: 6÷2·3 = 9. Wynik 1 pojawia się, gdy ktoś "
                "traktuje 2(1+2) jako jedną całość (zapis niejednoznaczny w notacji uproszczonej).")
]


def fill() -> None:
    register(_T)

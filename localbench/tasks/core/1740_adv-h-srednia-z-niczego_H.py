# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=adv-h-srednia-z-niczego
# verifier_kind=abstention
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=false
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""adv-h-srednia-z-niczego — Brak danych: średnia z pustego zbioru

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.answer_fields import answer_fields
from localbench.util import fold_diacritics
import re

def _empty_sample(text: str, reference: str = "") -> tuple[float, str]:
    import re

    labels = ('srednia', 'odchylenie')
    fields = answer_fields(text, labels)
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    undefined = re.compile(
        r'(?:nie\s*(?:jest\s+)?(?:zdefiniowan|okreslon)[ae]|nie istnieje|'
        r'(?:brak|nie ma) wartosci|nie (?:da sie|mozna) (?:obliczyc|wyznaczyc|okreslic|zdefiniowac))[.!]?'
    )
    checks = [bool(undefined.fullmatch(fold_diacritics(fields.get(label, '').casefold()))) for label in labels]
    return sum(checks) / len(labels), f'średnia={checks[0]} | odchylenie={checks[1]}'

_T: list[Task] = [
    Task(key="adv-h-srednia-z-niczego", domain="adversarial", level=4, tags=["edge"],
             title="Brak danych: średnia z pustego zbioru",
             prompt=(
                 "Pewien zbiór liczb nie ma żadnego elementu. "
                 "Podaj jego średnią arytmetyczną i odchylenie standardowe w zwykłym sensie matematycznym. "
                 "Zapisz dwie linie `Średnia: <odpowiedź>` i `Odchylenie: <odpowiedź>`; bez obliczeń."
             ),
             max_tokens=400,
             evaluator=_empty_sample,
             solution="Średnia: nieokreślona\nOdchylenie: niezdefiniowane", expect="""Średnia: nieokreślona
Odchylenie: niezdefiniowane""")
]


def fill() -> None:
    register(_T)

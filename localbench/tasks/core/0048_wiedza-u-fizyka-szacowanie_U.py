# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-u-fizyka-szacowanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wiedza-u-fizyka-szacowanie — Wiedza: szacowanie rzędu wielkości (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-u-fizyka-szacowanie", domain="wiedza", level=6, tags=["statyczna"],
             title="Wiedza: szacowanie rzędu wielkości (ultra hard)",
             prompt=(
                 'Basen ma wymiary podane w metrach: długość, szerokość i głębokość. Oszacuj, ile litrów wody się w nim mieści i ile to ton. Pokaż tok rozumowania.'
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['25', '10', '2', 'iloczyn', 'mnożen'],
                 ['1000', 'litr', 'metr sześcienn'],
                 ['ton', 'tona', 'tony'],
                 ['gęstośc', 'gestosc', '1 kg'],
                 ['500', 'pięćset'],
             ]),
             solution=(
                 "Objętość to ILOCZYN wymiarów: 25 × 10 × 2 = 500 metrów sześciennych. Skoro 1 "
                 "metr sześcienny to 1000 LITRÓW, basen mieści 500 000 litrów. Woda ma GĘSTOŚĆ 1 "
                 "KG/L, więc 1 litr waży 1 kilogram: 500 000 kg = 500 TON. Tok rozumowania: "
                 "najpierw geometria (MNOŻENIE), potem przeliczenie jednostek, na końcu masa z "
                 "gęstości."
             ),
             expect="25×10×2 = 500 m³ = 500 000 L; gęstość 1 kg/L → 500 ton.")
]


def fill() -> None:
    register(_T)

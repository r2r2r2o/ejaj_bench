# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-waga-dziewiec
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""v-top-waga-dziewiec — Logika: 9 kul, jedna cięższa, dwa ważenia

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-waga-dziewiec", domain="logika", level=5,
             title="Logika: 9 kul, jedna cięższa, dwa ważenia",
             prompt=(
                 "Masz 9 identycznych kul; jedna jest cięższa. Waga szalkowa, dwa ważenia. "
                 "Ile kul należy położyć na szalę w PIERWSZYM ważeniu, aby zawsze wskazać cięższą "
                 "po dwóch ważeniach? Podaj liczbę. Format: `Kule: <liczba>`"
             ),
             max_tokens=400,
             evaluator=number_is(3),
             expect="3. Dzielimy na trzy grupy po 3. Pierwsze ważenie: 3 vs 3. Jeśli równe — "
                    "ciężka jest w trzeciej trójce; jeśli nie — w cięższej trójce. Drugie ważenie "
                    "1 vs 1 rozstrzyga. Schemat 3-3-3 to jedyny, który mieści 3^2=9 przypadków.",
             solution="Kule: 3")
]


def fill() -> None:
    register(_T)

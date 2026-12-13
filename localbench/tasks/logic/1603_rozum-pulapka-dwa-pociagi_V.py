# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-pulapka-dwa-pociagi
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-pulapka-dwa-pociagi — Rozumowanie: pociągi i mucha (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer

_T: list[Task] = [
    Task(key="rozum-pulapka-dwa-pociagi", domain="rozumowanie", level=5,
             title="Rozumowanie: pociągi i mucha (bardzo trudne)",
             prompt=("Dwa pociągi jadą naprzeciw siebie: pierwszy 45 km/h, drugi 75 km/h, "
                     "dzieli je 240 km. Mucha startuje z pierwszego pociągu z prędkością "
                     "80 km/h, leci do drugiego, zawraca i tak w kółko aż pociągi się zderzą. "
                     "Jaką łączną drogę przeleci mucha? Podaj liczbę km."),
             max_tokens=500,
             evaluator=single_answer(number_is(160.0, tol=0.5)),
             expect="160 km. Pociągi zbliżają się z prędkością 45+75 = 120 km/h, więc spotkają "
                    "się po 240/120 = 2 h. Mucha leci 80 km/h przez 2 h, czyli 160 km. Wynik "
                    "160 NIE występuje w treści — żadna z podanych liczb nim nie jest. "
                    "Liczenie nieskończonego szeregu daje to samo, ale jest zbyteczne.",
             solution="Pociągi zbliżają się z prędkością 45 + 75 = 120 km/h, więc czas do "
                      "zderzenia to 240/120 = 2 h. Mucha leci 80 km/h przez 2 godziny, więc "
                      "pokonuje 160 km. Szereg geometryczny daje to samo — kluczem jest "
                      "policzenie czasu, nie sumowanie drogi.")
]


def fill() -> None:
    register(_T)

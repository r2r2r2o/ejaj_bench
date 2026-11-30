# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-pulapka-ilosc-krokow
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
"""rozum-pulapka-ilosc-krokow — Rozumowanie: ile cięć trzeba naprawdę (trudne)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="rozum-pulapka-ilosc-krokow", domain="rozumowanie", level=4,
             title="Rozumowanie: ile cięć trzeba naprawdę (trudne)",
             prompt=("Mamy prostokątny tort. Ile cięć nożem (proste cięcia, każdy przez cały blok) "
                     "trzeba, aby otrzymać dokładnie 8 równych kawałków? Podaj minimalną liczbę "
                     "cięć i wyjaśnij, dlaczego naiwna odpowiedź „7” jest błędna."),
             max_tokens=400,
             # prompt: „wyjaśnij, dlaczego naiwna odpowiedź 7 jest błędna”
             evaluator=number_is(3.0, tol=0.01, min_uzasadnienie=6),
             expect="3 cięcia: jedno przez środek wzdłuż, jedno w poprzek, jedno poziomo "
                    "(1 → 2 → 4 → 8 kawałków). Odpowiedź 7 to liczenie „n kawałków = n−1 cięć”, "
                    "które działa tylko przy cięciu po kolei jednego kawałka, a nie całego bloku.",
             solution="3 cięcia: przez środek wzdłuż, w poprzek i poziomo. W tym konkretnym "
                      "układzie wzajemnie prostopadłe płaszczyzny przecinają dotychczasowe "
                      "kawałki na połowy: 1→2→4→8 równych części. Dwa proste cięcia dają "
                      "najwyżej cztery części, więc trzy są minimalne. Siedem nie jest konieczne: "
                      "jedno cięcie może dzielić kilka kawałków. Nie każde cięcie przez cały "
                      "blok podwaja liczbę części.")
]


def fill() -> None:
    register(_T)

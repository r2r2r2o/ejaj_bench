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
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-pulapka-simpson", domain="dane", level=5,
             title="Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)",
             prompt=("Leczenie X vs Y, dwóch grup pacjentów:\n"
                     "• Łagodni: X 90/100 wyzdrowień, Y 80/100.\n"
                     "• Ciężcy: X 10/100, Y 30/100.\n"
                     "Łącznie X ma 100/200, Y ma 110/200. Które leczenie wygrywa w każdej "
                     "warstwie osobno, a które w podsumowaniu? Czy dane pokazują paradoks Simpsona? Uzasadnij."),
             max_tokens=550,
             evaluator=must_have([
                 [["x wygrywa", "x lepsze", "x jest lepsze", "90 vs 80", "90 > 80"]],
                 [["y wygrywa", "y lepsze", "y jest lepsze", "30 vs 10", "30 > 10"]],
                 [["110/200", "55%", "110 vs 100", "110 > 100"]],
                 [["nie jest paradoks", "nie ma paradoks", "nie zachodzi paradoks", "nie pokazują paradoks", "nie pokazuje paradoks", "nie dowodzi paradoks", "nie jest to paradoks"]],
             ]),
             expect="""X wygrywa u łagodnych, Y u ciężkich i łącznie. Równe proporcje grup, różne wyniki w warstwach: to nie paradoks Simpsona.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: y wygrywa, y lepsze, y jest lepsze, 30 vs 10, 30 > 10, 110/200, 55%, 110 vs 100, 110 > 100, nie jest paradoks, nie ma paradoks, nie zachodzi paradoks, nie pokazują paradoks, nie pokazuje paradoks, nie dowodzi paradoks, nie jest to paradoks.""",
             solution="X wygrywa w grupie łagodnych (90 vs 80), Y wygrywa u ciężkich (30 vs 10), a łącznie Y ma 110/200 czyli 55% wobec 50% X. To nie jest paradoks Simpsona: obie metody mają takie same proporcje grup, a kierunki wyników w warstwach są przeciwne, więc nie ma odwrócenia wspólnego trendu.")
]


def fill() -> None:
    register(_T)

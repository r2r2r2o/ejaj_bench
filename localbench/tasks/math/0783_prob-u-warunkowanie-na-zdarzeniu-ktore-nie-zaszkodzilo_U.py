# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo — Probabilistyka: warunkowanie na zdarzeniu, które już zaszło (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo", domain="probabilistyka",
             level=6, tags=["edge"],
             title="Probabilistyka: warunkowanie na zdarzeniu, które już zaszło (U)",
             prompt=(
                 "Sto osób losuje po jednej karcie z talii. Pierwszych dziesięciu kolejno "
                 "odkrywa — żaden nie ma asa pik. Jedenasta osoba ma dostać kartę. Czy jej szansa "
                 "na asa pików zmieniła się względem pierwszej osoby, gdyby ta ciągnęła z pełnej "
                 "talii? Uzasadnij liczbowo."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["1/52", "1 / 52", "0,0192", "1,92%", "0.0192"],
                 ["1/42", "1 / 42", "0,0238", "2,38%", "2.4%", "42"],
                 ["pozostałych", "pozostalych", "pozostałe", "pozostale", "nie jest o tej karcie",
                  "niezależn", "niezalezn"],
                 ["informacj", "odkryt", "usunięt", "usuniet", "warunkow", "odjęt", "odjet"],
                 ["karty zostały", "karty zostaly", "pozostał", "pozostal", "pełnej talii", "pelnej talii"],
             ]),
             solution=(
                 "Szansa osoby PIERWSZEJ z pełnej talii to 1/52. Po odkryciu dziesięciu kart "
                 "wiemy, że żadna nie była asem pik — tych kart NIE MA już w talii, zostały 42 "
                 "karty, a informacja „żaden nie miał asa pik” nie jest o tej karcie, tylko o "
                 "pozostałych. Dla JEDENASTEJ osoby prawdopodobieństwo, że wylosuje asa pik, "
                 "wynosi więc 1/42. Liczbowo: 1/52 ≈ 0,0192 (1,92%), 1/42 ≈ 0,0238 (2,38%) — "
                 "szansa wzrosła, bo zbiór możliwości się zmniejszył o karty PEWNIE niebędące asem "
                 "pik. Nie jest to błąd gracza: różnica nie wynika z „nagrody za czekanie”, tylko "
                 "z WARUNKOWANIA na OBSERWACJĘ, która usunęła część możliwości. Gdyby dziesiąta "
                 "osoba odłożyła kartę ZAKRYTĄ (nie wiedząc, co ma), szansa jedenastej zostałaby "
                 "1/52 — bo przybyłaby informacja równoważna."
             ),
             expect="1/52 ≈ 1,92% dla pierwszej, 1/42 ≈ 2,38% dla jedenastej — warunkowanie na "
                    "odkryciu usuwa karty z talii.")
]


def fill() -> None:
    register(_T)

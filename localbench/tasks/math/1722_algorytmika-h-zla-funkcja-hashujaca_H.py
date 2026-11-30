# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-h-zla-funkcja-hashujaca
# verifier_kind=rubric_judge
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
"""algorytmika-h-zla-funkcja-hashujaca — Algorytmika: słownik działa jak lista (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="algorytmika-h-zla-funkcja-hashujaca", domain="algorytmika",
             level=4, tags=["edge"],
             title="Algorytmika: słownik działa jak lista (H)",
             prompt=(
                 "Struktura z haszowaniem ma 10 000 elementów, a operacja wyszukiwania trwa "
                 "dłużej niż w zwykłej liście. Funkcja mieszająca to `hash = długość_klucza`, "
                 "a rozmiar tablicy to 97 kubełków. Wyjaśnij, co się dzieje, i policz, ile "
                 "średnio elementów trafia do jednego kubełka."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["103", "10 000 / 97", "10000/97", "około 103", "okolo 103", "średnio 103",
                  "srednio 103"],
                 ["kolizj", "kolizji", "kolizj", "zderzen"],
                 ["ta sama długoś", "tej samej długoś", "tyle samo znak", "rozmiar klucza",
                  "liczba znakow", "liczba znaków"],
                 ["o(n)", "liniow", "list", "łańcuch", "lancuch", "sekwencyjn"],
                 ["równomiern", "rownomiern", "rozproszen", "rozproszenie", "rozkład", "rozklad"],
             ]),
             solution=(
                 "Funkcja mieszająca zwraca DŁUGOŚĆ KLUCZA, więc wszystkie klucze o tej samej "
                 "długości lądują w JEDNYM kubełku — nie ma żadnego ROZPROSZENIA. Przy 10 000 "
                 "elementach i 97 kubełkach średnio wypada 10 000 / 97 ≈ 103 elementy na "
                 "kubełek, a w praktyce całe grupy kluczy (np. wszystkie 8-znakowe) siedzą w "
                 "jednym — więc przeszukiwanie kubełka staje się przeszukiwaniem LISTY "
                 "(łańcucha kolizji) o długości setek, czyli koszt rośnie do O(n). Do tego "
                 "dochodzi porównywanie kluczy przy każdej KOLIZJI, co tylko pogarsza wynik. "
                 "Poprawna funkcja musi mieć dwie cechy: (1) RÓWNOMIERNY rozkład wartości na "
                 "przestrzeń kubełków — każdy kubełek dostaje podobną liczbę elementów, (2) "
                 "lawinowość — mała zmiana klucza zmienia wiele bitów wyniku (mieszanie). "
                 "Dobre praktyki: brać pod uwagę wszystkie znaki (np. `h = 31·h + znak`, jak w "
                 "Javie), a nie tylko długość; używać funkcji z rodziny Murmur/FNV albo gotowej "
                 "z biblioteki. Jeśli klucze są z góry znane i mogą być złośliwe, dodać "
                 "losową sól (hash randomization), inaczej atakujący poda klucze z tą samą "
                 "wartością i wymusi degenerację (hash flooding)."
             ),
             expect="103 elementy na kubełek, kolizje grupują klucze o tej samej długości → O(n); "
                    "potrzebna równomierna, mieszająca funkcja.")
]


def fill() -> None:
    register(_T)

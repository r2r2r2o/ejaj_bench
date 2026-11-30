# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-v-drzewo-przedzialowe
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-v-drzewo-przedzialowe — Struktury: suma zakresu liczona od nowa przy każdej zmianie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-v-drzewo-przedzialowe", domain="struktury_danych", level=5,
             tags=["statyczna"],
             title="Struktury: suma zakresu liczona od nowa przy każdej zmianie",
             prompt=(
                 "Raport pokazuje zbiorcze wyniki za kolejne okresy; dane zmieniają się "
                 "często, a każde przeliczenie od nowa trwa dłużej niż wyświetlenie. Opisz, jak "
                 "zorganizować przechowywanie danych, żeby i zmiana, i odczyt były szybkie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["drzewo przedzialow", "drzewo segmentow", "drzewo fenwicka", "drzewo", "struktur"],
                 ["węzeł", "wezel", "liśc", "lisc", "korzen", "korzeń"],
                 ["sum", "agregacj", "przedzia", "zakres"],
                 ["aktualizacj", "zmian", "odśwież", "odswiez", "punktow", "logarytmiczn"],
             ]),
             solution=(
                 "Zamiast liczyć SUMĘ od nowa, trzyma się częściowe wyniki w DRZEWIE "
                 "PRZEDZIAŁOWYM (drzewo segmentów) albo w drzewie FENWICKA: każdy WĘZEŁ przechowuje "
                 "agregację swojego ZAKRESU, LIŚCIE pojedyncze wartości, a KORZEŃ całość. "
                 "AKTUALIZACJA punktu zmienia wartości tylko na ścieżce od liścia do korzenia, a "
                 "zapytanie o PRZEDZIAŁ składa wynik z kilku węzłów — jedno i drugie kosztuje "
                 "LOGARYTMICZNIE, zamiast liniowo. Alternatywy: sumy prefiksowe (szybki odczyt, "
                 "droga aktualizacja) przy danych rzadko zmienianych albo okresowe przeliczanie "
                 "wsadowe, gdy świeżość nie jest krytyczna. Wybór zależy od proporcji odczytów i "
                 "zmian, ale nigdy nie warto przeliczać całości przy każdym żądaniu."
             ),
             expect="""Częściowe agregacje w drzewie przedziałowym/Fenwicka; aktualizacja i zapytanie logarytmiczne.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: drzewo przedzialow, drzewo segmentow, drzewo fenwicka, drzewo, struktur, węzeł, wezel, liśc, lisc, korzen, korzeń.""")
]


def fill() -> None:
    register(_T)

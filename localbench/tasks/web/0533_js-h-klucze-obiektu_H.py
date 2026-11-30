# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-h-klucze-obiektu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""js-h-klucze-obiektu — JavaScript: kolejność kluczy w obiekcie nie jest taka, jak zapisano

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-h-klucze-obiektu", domain="javascript", level=4,
             tags=["edge", "statyczna"],
             title="JavaScript: kolejność kluczy w obiekcie nie jest taka, jak zapisano",
             prompt=(
                 "Zbudowałeś obiekt, wpisując identyfikatory po kolei, a przy odczycie dostałeś "
                 "je w innym porządku — nazwy pól zachowują się inaczej. Wyjaśnij regułę "
                 "porządkowania i wskaż strukturę, która dla każdego wpisu zachowa kolejność "
                 "dodawania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["indeks", "całkowit", "calkowit", "numeryczn", "liczb", "rosnąc", "rosnac"],
                 ["wstawien", "wstawiania", "kolejność dodania", "kolejnosc dodania", "wpisania"],
                 ["map", "mapa", "kolekcj", "struktur", "tablic"],
                 ["tekst", "napis", "string", "symbol", "nieindeks", "nie-indeks"],
             ]),
             solution=(
                 "W zwykłym obiekcie klucze będące CAŁKOWITYMI INDEKSAMI są zawsze zwracane w "
                 "kolejności ROSNĄCEJ numerycznie, niezależnie od kolejności WPISANIA. Dopiero "
                 "pozostałe klucze TEKSTOWE (i symbole) idą w kolejności WSTAWIENIA. Dlatego "
                 "obiekt nie nadaje się na uporządkowaną kolekcję liczbowych identyfikatorów. "
                 "Struktura, która zachowuje kolejność wstawiania dla wszystkich kluczy, to "
                 "MAPA (albo tablica par, jeśli klucze się powtarzają) — obiekt traktujemy jako "
                 "zbiór nazwanych pól, nie jako kolekcję."
             ),
             expect="Klucze-indeksy rosnąco, tekstowe w kolejności wstawienia; Map zachowuje kolejność.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-h-dziedziczenie-zamiast-kompozycji
# verifier_kind=rubric_judge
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
"""wzorce-h-dziedziczenie-zamiast-kompozycji — Wzorce: klasa dziedziczy po liście i psuje wszystko (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-h-dziedziczenie-zamiast-kompozycji", domain="wzorce",
             level=4, tags=["edge"],
             title="Wzorce: klasa dziedziczy po liście i psuje wszystko (H)",
             prompt=(
                 "Klasa `Koszyk extends ArrayList<Produkt>` dodała metodę `dodaj(Produkt)`, która "
                 "sprawdza limit i woła `super.add`. Po pewnym czasie okazało się, że limit da "
                 "się obejść przez `addAll` i `set`, a inna klasa w projekcie zaczęła traktować "
                 "koszyk jak zwykłą listę i psuć jego niezmienniki. Jak nazywa się ten problem "
                 "i jak go rozwiązać?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["krucha baz", "kruchej baz", "fragile base", "kruchoś", "kruch"],
                 ["kompozycj", "kompozycji", "zawier", "opakow", "delegacj", "składnik", "skladnik"],
                 ["niezmiennik", "gwarantow", "inwariant"],
                 ["odziedziczon", "wystawion", "omija"],
                 ["interfejs", "delegacj", "zawier"],
             ]),
             solution=(
                 "To KRUCHE BAZY (fragile base class): dziedzicząc po `ArrayList`, klasa "
                 "odziedziczyła CAŁE PUBLICZNE API listy — `addAll`, `set`, `remove`, iterator — "
                 "i każda z tych METOD omija sprawdzenie limitu. Nie da się tego naprawić "
                 "nadpisując jedną metodę, bo niezmiennik musi być pilnowany w KAŻDEJ drodze "
                 "zmiany stanu, a kontrakt kolekcji jest szeroki i może się zmieniać wraz z "
                 "wersją biblioteki. Dodatkowo inne klasy traktują obiekt jako LISTĘ, bo "
                 "dziedziczenie mówi „koszyk JEST listą”, i zaczynają używać go tam, gdzie "
                 "potrzebna jest zwykła kolekcja — a wtedy gwarancje koszyka przestają "
                 "obowiązywać. Rozwiązanie: KOMPOZYCJA zamiast dziedziczenia — klasa ZAWIERA "
                 "prywatną listę (SKŁADNIK) i wystawia tylko własne, wąskie API (dodawanie, "
                 "`usun`, `rozmiar`), a jeśli musi być używana jako kolekcja, to przez "
                 "INTERFEJS i DELEGACJĘ z jawnym pilnowaniem limitów. Wtedy nie ma "
                 "odziedziczonych metod, nie ma obietnicy „JEST listą”, a niezmiennik jest "
                 "pilnowany w jednym miejscu. Zasada: dziedzicz, gdy naprawdę zachodzi relacja "
                 "typu (i gdy klasa bazowa jest projektowana do dziedziczenia); w przeciwnym "
                 "razie zawieraj."
             ),
             expect="Krucha baza: odziedziczone API omija niezmiennik. Kompozycja + delegacja "
                    "i wąskie API.")
]


def fill() -> None:
    register(_T)

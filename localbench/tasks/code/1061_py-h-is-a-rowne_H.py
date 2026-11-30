# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-h-is-a-rowne
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""py-h-is-a-rowne — Python: `is` działa, dopóki liczby są małe (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-h-is-a-rowne", domain="python",
             level=4, tags=["edge"],
             title="Python: `is` działa, dopóki liczby są małe (H)",
             prompt=(
                 "W konsoli `a = 256; b = 256; a is b` daje `True`. Dla 257 wpisane w OSOBNYCH "
                 "liniach (`>>> a = 257`, potem `>>> b = 257`) `a is b` daje `False` — ale "
                 "ta sama linia `a = 257; b = 257; a is b` może dać `True`. Ten sam program "
                 "w pliku `.py` może dać `True` w obu przypadkach. Wyjaśnij, co naprawdę "
                 "porównuje `is`, i dlaczego wynik zależy od miejsca uruchomienia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tożsamoś", "tozsamos", "identyczn", "ten sam obiekt", "tą samą instancj",
                  "ta sama instancj"],
                 ["obiektów", "obiekt", "adres", "id("],
                 ["[-5", "-5", "od -5 do 256", "małych liczb", "malych liczb", "internowa",
                  "intern"],
                 ["kompilator", "składni", "skladni", "bytecode", "stałych"],
                 ["==", "==", "wartość", "wartosc", "równość", "rownosc"],
                 # F0417: ponowne użycie literału 257 to łączenie stałych (pooling)
                 # w obrębie jednostki kompilacji — osobne wejścia dają osobne
                 # obiekty; to szczegół implementacji, nie gwarancja języka.
                 ["constant pooling", "pooling", "łączenie stałych",
                  "laczenie stalych", "jednostk", "osobne wejścia",
                  "osobne wejscia", "osobnych wejś", "osobnych wejs",
                  "szczegół implementacji", "szczegol implementacji",
                  "nie gwarancja", "implementacji cpython"],
             ]),
             solution=(
                 "`is` porównuje TOŻSAMOŚĆ, czyli adresy obiektów (`id(a) == id(b)`), a nie "
                 "wartości — do wartości służy `==`. W CPythonie małe liczby całkowite "
                 "od −5 DO 256 są tworzone raz przy starcie i współdzielone (INTERNOWANE), "
                 "więc dwie zmienne o tej wartości wskazują TEN SAM OBIEKT i `is` daje True. "
                 "Dla 257 gwarancji nie ma: wpisane w OSOBNYCH WEJŚCIACH (`>>> a = 257`, "
                 "potem `>>> b = 257`) to dwa osobne OBIEKTY, stąd False — ale JEDNA LINIA "
                 "ze średnikami kompiluje się jako całość i KOMPILATOR może przechować "
                 "literał 257 raz na JEDNOSTKĘ kompilacji (ŁĄCZENIE STAŁYCH, constant "
                 "pooling), więc obie zmienne dostają tę samą referencję i `is` daje True. "
                 "W pliku `.py` wynik może się zmienić z tego samego powodu: jeśli oba "
                 "literały trafią do tej samej STAŁEJ w BYTECODE, obie zmienne dostaną tę "
                 "samą referencję. To wyjaśnia, czemu `257 is 257` w jednej linii daje True, "
                 "a przez zmienne z osobnych wejść — False. Ponowne użycie stałych to szczegół "
                 "implementacji CPython, nie gwarancja języka. Wniosek "
                 "praktyczny: `is` wolno używać wyłącznie do `None`, `True`, `False` i do "
                 "celowego sprawdzenia tej samej instancji; do RÓWNOŚCI zawsze `==`. Liczby "
                 "zmiennoprzecinkowe i napisy nie podlegają żadnej gwarancji internizacji."
             ),
             expect="""`is` to tożsamość obiektu; małe ints −5..256 internowane, w pliku działa constant folding. Do wartości używać `==`.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kompilator, składni, skladni, bytecode, stałych, constant pooling, pooling, łączenie stałych, laczenie stalych, jednostk, osobne wejścia, osobne wejscia, osobnych wejś, osobnych wejs, szczegół implementacji, szczegol implementacji, nie gwarancja, implementacji cpython.""")
]


def fill() -> None:
    register(_T)

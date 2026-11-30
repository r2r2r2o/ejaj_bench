# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-v-scanf-i-niezainicjalizowana-zmienna
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""c-v-scanf-i-niezainicjalizowana-zmienna — C: zmienna niezainicjalizowana wychodzi „przypadkiem” poprawna (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-v-scanf-i-niezainicjalizowana-zmienna", domain="c",
             level=5,
             title="C: zmienna niezainicjalizowana wychodzi „przypadkiem” poprawna (V)",
             prompt=(
                 "Program czyta liczbę przez `scanf(\"%d\", &n)` i wypisuje `n`. Gdy użytkownik "
                 "wpisze tekst, program wypisuje jakąś liczbę — inną na różnych komputerach — "
                 "i działa dalej. Wersja z `-O2` wypisuje 0. Wyjaśnij, skąd bierze się liczba, "
                 "i jak to naprawić poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wartość zwracan", "wartosc zwracan", "zwraca", "return", "wynik scanf"],
                 ["1", "jeden", "liczbę wczytanych", "liczbe wczytanych", "nie udało", "nie udalo"],
                 ["niezainicjalizowan", "niezainicjalizowan", "nie zainicjalizowan", "śmieci", "smieci",
                  "stos", "stosu"],
                 ["optymalizator", "optymalizacj", "undefinied", "undefined", "niezdefiniowan",
                  "niezdefiniowane zachowanie"],
                 # F0423: strażnik ze zwrotem (odczyt tylko po udanym przypisaniu)
                 # wystarcza — inicjalizacja to pas bezpieczeństwa, nie wymóg.
                 ["init", "= 0", "zeruj", "wyzeruj", "zainicjalizuj", "zainicjuj",
                  "strażnik", "straznik", "guard", "wcześniej zakończ", "wczesniej zakoncz",
                  "zwróć błąd", "zwroc blad", "nie czytaj", "nie odczytuj",
                  "tylko po udanym", "wyłącznie po udanej konwersji", "zdominowan"],
             ]),
             solution=(
                 "`scanf` nic nie wpisało, ale nikt nie sprawdził jego WYNIKU: funkcja ZWRACA "
                 "liczbę pomyślnie wczytanych pól i przy tekście zamiast liczby zwraca 0 — "
                 "a zmienna `n` zostaje NIEZAINICJALIZOWANA. Wypisuje więc to, co leżało na "
                 "STOSIE pod jej adresem: resztki po poprzednich wywołaniach, adresy, dowolne "
                 "ŚMIECI — stąd inna liczba na każdym komputerze. To NIEZDEFINIOWANE ZACHOWANIE, "
                 "a nie „losowa wartość”: kompilator z `-O2` może założyć, że zmienna została "
                 "przypisana, i „udowodnić”, że skoro ścieżka z `scanf` nie wykonała przypisania, "
                 "to… wypisać ZERO albo usunąć kod. Poprawka: sprawdzać wynik `scanf`, np. "
                 "`if (scanf(\"%d\", &n) != 1) { /* obsłuż błąd */ }` — dokładnie JEDEN wczytany "
                 "element oznacza sukces — i nie czytać `n` na ścieżce błędu (STRAŻNIK ze "
                 "zwrotem). Taki strażnik WYSTARCZA: inicjalizacja (`int n = 0;`, ZEROWANIE "
                 "przy deklaracji) to dodatkowy pas bezpieczeństwa, konieczny tylko gdyby "
                 "jakaś ścieżka czytała zmienną mimo nieudanego wczytania. Sama inicjalizacja "
                 "bez sprawdzenia wyniku ukrywa błąd. Liczy się zasada: każdy odczyt musi być "
                 "ZDOMINOWANY udanym przypisaniem. "
                 "Uwaga na `%d` przy zbyt dużej liczbie: przepełnienie też jest niezdefiniowane, "
                 "więc do wczytywania liczb od użytkownika lepiej użyć `fgets` + `strtol` "
                 "z kontrolą zakresu."
             ),
             expect="""scanf zwraca liczbę wczytanych pól (0 przy tekście); zmienna zostaje ze śmieciami ze stosu — sprawdzać wynik i inicjalizować.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: optymalizator, optymalizacj, undefinied, undefined, niezdefiniowan, niezdefiniowane zachowanie, init, = 0, zeruj, wyzeruj, zainicjalizuj, zainicjuj, strażnik, straznik, guard, wcześniej zakończ, wczesniej zakoncz, zwróć błąd, zwroc blad, nie czytaj, nie odczytuj, tylko po u.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-u-strategia-wybrana-w-konstruktorze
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
"""wzorce-u-strategia-wybrana-w-konstruktorze — Wzorce: strategia wybrana raz, a wymagania się zmieniają (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-u-strategia-wybrana-w-konstruktorze", domain="wzorce",
             level=6,
             title="Wzorce: strategia wybrana raz, a wymagania się zmieniają (U)",
             prompt=(
                 "Klasa wybiera algorytm w konstruktorze na podstawie konfiguracji i trzyma go "
                 "w polu prywatnym. Testy przechodzą. W produkcji okazało się, że dla 5% "
                 "przypadków trzeba innego algorytmu — zależnie od danych wejściowych, a nie od "
                 "konfiguracji. Zespół chce dodać setter. Wyjaśnij, dlaczego to gorsze "
                 "rozwiązanie niż zmiana wzorca, i co właściwie należy zrobić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["wstrzykiwan", "wstrzykiw", "wstrzyknięt", "wstrzyknie", "dependency injection",
                  "wstrzykiwanie zależnoś", "wstrzykiwanie zaleznos"],
                 ["kontekst", "sygnał", "sygnal", "wywołania", "wywolania", "dziedzinow"],
                 ["mutowaln", "publiczn", "zmiana stanu", "zmieniac stan", "zmieniać stan",
                  "wątkach", "watkach"],
                 ["dobór", "wybór", "wybor", "dobrac", "dobrać", "wybrać", "wybrac", "polityka", "polityk"],
                 ["testowaln", "trudny do przetestowania", "mock", "wymien", "niezmienny"],
             ]),
             solution=(
                 "Problem nie polega na tym, że strategii nie da się zmienić — polega na tym, że "
                 "WYBÓR STRATEGII został podjęty w ZŁYM MIEJSCU. Konstruktor zna tylko "
                 "konfigurację, a decyzja zależy od DANYCH WEJŚCIOWYCH, czyli od KONTEKSTU "
                 "wywołania; żaden SETTER tego nie naprawi, bo przesuwa decyzję do wołającego, "
                 "który nie ma wiedzy, którą strategię wybrać — i w praktyce każdy klient "
                 "zacznie robić własne `if`y. To rozjeżdża tę samą logikę po całym systemie i "
                 "zamienia jeden warunek w dziesięć. Właściwe rozwiązania: (1) przenieść WYBÓR "
                 "do wnętrza obiektu — metoda dobiera strategię na podstawie parametrów "
                 "wywołania (POLITYKA wyboru w jednym miejscu) albo (2) WSTRZYKIWAĆ strategię "
                 "z zewnątrz (DEPENDENCY INJECTION) i wybierać ją w fabryce/rejestrze przed "
                 "utworzeniem obiektu, a nie mutować go w trakcie życia. Setter jest zły "
                 "dodatkowo z powodu MUTOWALNOŚCI stanu: obiekt, który zmienia zachowanie w "
                 "trakcie, jest trudny do przetestowania (trzeba ustawić stan przed każdym "
                 "testem), nie jest bezpieczny w WĄTKACH (dwa wątki mogą zobaczyć różne "
                 "strategie) i łamie oczekiwania wołających. Reguła: jeśli decyzja zależy od "
                 "danych, a nie od konfiguracji, to nie jest konfiguracja — to logika "
                 "dziedzinowa i należy do obiektu albo do jawnej polityki; jeśli natomiast "
                 "strategia jest naprawdę stała, nie dodawaj settera „na wszelki wypadek”, bo "
                 "zamieniasz obiekt niezmienny w mutowalny, żeby rozwiązać problem, który tkwi "
                 "gdzie indziej."
             ),
             expect="""Nie setter, a przeniesienie wyboru do polityki wewnątrz obiektu albo wstrzykiwanie strategii; mutowalny stan psuje testy i wątki.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontekst, sygnał, sygnal, wywołania, wywolania, dziedzinow, testowaln, trudny do przetestowania, mock, wymien, niezmienny.""")
]


def fill() -> None:
    register(_T)

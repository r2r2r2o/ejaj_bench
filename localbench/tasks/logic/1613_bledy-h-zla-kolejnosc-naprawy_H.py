# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-h-zla-kolejnosc-naprawy
# verifier_kind=abstention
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
"""bledy-h-zla-kolejnosc-naprawy — Błędy: naprawa, która ukrywa przyczynę (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-h-zla-kolejnosc-naprawy", domain="bledy", level=4,
             tags=["edge"],
             title="Błędy: naprawa, która ukrywa przyczynę (H)",
             prompt=(
                 "Aplikacja wywala się przy uruchomieniu z komunikatem o brakującym pliku "
                 "konfiguracyjnym. Ktoś „naprawia” to, dodając pusty plik o tej nazwie. "
                 "Program startuje, ale po tygodniu przestaje działać w inny sposób. Wyjaśnij, "
                 "dlaczego to nie była naprawa, i jak postępować poprawnie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["objaw", "skutek", "maskuje", "ukrywa", "zagłusza", "zaglusza"],
                 ["przyczyn", "źródł", "zrodl", "korzen", "root cause"],
                 ["konfiguracj", "konfiguracj"],
                 ["domyśln", "wartości domyśl", "wartosci domysl", "walidacj", "sprawdzen"],
             ]),
             solution=(
                 "Pusty plik leczy OBJAW (komunikat o braku pliku), a nie PRZYCZYNĘ — dlaczego "
                 "pliku nie było i jakie wartości powinien zawierać. Program startuje z pustą "
                 "KONFIGURACJĄ, więc działa na przypadkowych WARTOŚCIACH DOMYŚLNYCH, a błąd "
                 "wychodzi później, daleko od miejsca powstania — tak powstaje awaria trudna do "
                 "zdiagnozowania. Poprawnie: ustalić źródło braku pliku (błąd wdrożenia, zła "
                 "ścieżka), dostarczyć komplet KONFIGURACJI z środowiska, dodać WALIDACJĘ "
                 "przy starcie (fail fast: brak wymaganego klucza = jasny błąd, nie ciche zero) "
                 "i SPRAWDZENIE w testach. Zasada: naprawa usuwa PRZYCZYNĘ, nie komunikat."
             ),
             expect="Pusty plik maskuje objaw; program działa na wartościach domyślnych i psuje "
                    "się później; potrzebna walidacja konfiguracji (fail fast) i znalezienie przyczyny.")
]


def fill() -> None:
    register(_T)

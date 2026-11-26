"""prog-v-timeout-nie-przerywa — Programowanie: timeout zwrócił błąd, a operacja trwa (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-v-timeout-nie-przerywa", domain="programowanie",
             difficulty=4,
             title="Programowanie: timeout zwrócił błąd, a operacja trwa (V)",
             prompt=(
                 "Funkcja biblioteczna wykonuje zewnętrzne wywołanie z limitem 5 sekund. Po "
                 "przekroczeniu zwraca błąd, ale po stronie usługi zdalnej operacja trwa dalej i "
                 "kończy się sukcesem. Klient widzi błąd, dane jednak zostały zapisane. "
                 "Wyjaśnij, dlaczego limit czasu nie zatrzymuje pracy, i jak to obsłużyć."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["nie przerywa", "nie zatrzymuje", "nie anuluje", "nie anuluj", "po stronie",
                  "zdaln", "u nadawcy"],
                 ["klient", "wywołując", "przestaje czekać", "przestaje czekac", "przerywa czekanie"],
                 ["anulowani", "cancellation", "cancel", "przekazać limit", "przekazac limit",
                  "propagacj"],
                 ["niepewn", "nie wiadomo", "rozstrzygn", "odwracaln", "kompensacj"],
                 ["sprawdź stan", "sprawdz stan", "odczytaj stan", "polling", "zapytaj o status",
                  "status"],
             ]),
             solution=(
                 "Limit czasu działa PO STRONIE KLIENTA: wywołujący przestaje CZEKAĆ, ale nie "
                 "ma sposobu zatrzymać pracy, która już się zaczęła u usługi ZDALNEJ. To "
                 "asymetria sieci: klient porzuca oczekiwanie, serwer kończy pracę. W efekcie "
                 "stan jest NIEPEWNY — nie wiadomo, czy operacja się wykonała, a kod traktuje "
                 "timeout jak porażkę. Poprawne podejście ma trzy elementy: (1) PRZEKAZAĆ limit "
                 "dalej (propagacja kontekstu z terminem), żeby usługa zdalna sama przerwała "
                 "pracę, gdy termin minie — to ANULOWANIE po stronie wykonawcy (cancellation), "
                 "a nie tylko rezygnacja klienta; (2) zaprojektować operację jako IDEMPOTENTNĄ "
                 "albo ODWRACALNĄ, żeby po timeoucie można było bezpiecznie sprawdzić "
                 "STATUS (zapytać o stan operacji po jej identyfikatorze) albo wykonać "
                 "KOMPENSACJĘ; (3) nie traktować timeoutu jako dowodu porażki — to sygnał "
                 "„stan NIEZNANY”, wymagający rozstrzygnięcia. Wniosek: limit czasu chroni "
                 "dostępność wywołującego, nie zmienia świata po drugiej stronie; kto tego nie "
                 "uwzględni, ten dostaje błędy przy udanych operacjach."
             ),
             expect="Timeout to rezygnacja klienta, nie anulowanie pracy; trzeba przekazać termin, "
                    "mieć idempotencję i sprawdzać status po timeoucie.")
]


def fill() -> None:
    register(_T)

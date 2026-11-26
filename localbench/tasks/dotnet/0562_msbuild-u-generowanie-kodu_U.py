"""msbuild-u-generowanie-kodu — MSBuild: generowany kod nie odświeża się przy zmianie szablonu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-u-generowanie-kodu", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: generowany kod nie odświeża się przy zmianie szablonu",
             prompt=(
                 "Część kodu powstaje z szablonów w trakcie budowania. Po zmianie szablonu "
                 "wynikowy kod zostaje stary, a w innym wypadku przebudowuje się bez potrzeby. "
                 "Opisz, jak opisać ten krok, żeby działał poprawnie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wejści", "wejsci", "wyjści", "wyjsci", "deklaracj", "zależnośc", "zaleznos"],
                 ["znacznik", "czas", "nowsz", "starsz", "porówn", "porown", "przyrost"],
                 ["szablon", "generator", "źródł", "zrodl", "wersjonowan", "zależn", "zalezn"],
                 ["katalog", "pośredn", "posredn", "czyszczen", "usun", "nie mieszaj", "osobn"],
                 ["cel", "zadanie", "urucham", "wywoł", "wywol", "narzędzi", "narzedzi", "kompilacj"],
             ]),
             solution=(
                 "Krok generujący musi mieć JAWNIE zadeklarowane WEJŚCIA (szablony, konfigurację, "
                 "wersję generatora) i WYJŚCIA (pliki wynikowe). Wtedy system porówna ZNACZNIKI "
                 "CZASU i uruchomi krok tylko wtedy, gdy wejście jest NOWSZE niż wyjście, albo "
                 "gdy wyjścia brakuje. Objawy z pytania mają dwie różne przyczyny: brak wpisu o "
                 "SZABLONIE w wejściach daje efekt „stary kod”, a zbyt szerokie wejścia (np. cały "
                 "katalog z nieistotnymi plikami) dają przebudowę bez potrzeby. Dodatkowo: "
                 "pliki wynikowe w OSOBNYM katalogu POŚREDNIM, kasowanym przy czyszczeniu, żeby "
                 "nie mieszały się ze źródłami i nie trafiały do repozytorium; a cel "
                 "wywoływany w odpowiedniej KOLEJNOŚCI, przed kompilacją. Wersja GENERATORA też "
                 "jest wejściem — po jego aktualizacji kod musi powstać od nowa."
             ),
             expect="Jawne wejścia i wyjścia z porównaniem znaczników czasu; szablon i wersja generatora w wejściach, osobny katalog pośredni.")
]


def fill() -> None:
    register(_T)

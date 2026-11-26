"""nuget-h-pakiet-nie-widzi — NuGet: pakiet istnieje, a projekt go nie widzi

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-h-pakiet-nie-widzi", domain="nuget", difficulty=3,
             tags=["edge", "statyczna"],
             title="NuGet: pakiet istnieje, a projekt go nie widzi",
             prompt=(
                 "Pakiet jest opublikowany i widoczny w przeglądarce, ale projekt nie potrafi go "
                 "pobrać — dostaje informację, że nie ma takiej wersji. Wyjaśnij możliwe "
                 "przyczyny i jak je rozdzielić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["źródł", "zrodl", "feed", "repozytori", "rejestr", "kanał", "kanal", "nuget.org"],
                 ["wersj", "przedpublikacj", "wstępn", "wstepn", "podglądow", "podgladow", "preview", "beta"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "odśwież", "odswiez", "przywróc", "przywroc"],
                 ["uprawnie", "poświadczen", "poswiadczen", "klucz", "token", "prywatn"],
             ]),
             solution=(
                 "Najczęściej pakiet leży w innym ŹRÓDLE niż to skonfigurowane w projekcie "
                 "(prywatny kanał, inny rejestr) albo ma WERSJĘ wstępną, którą trzeba jawnie "
                 "dopuścić — narzędzia domyślnie pomijają wersje przedpublikacyjne. Trzecia "
                 "przyczyna to BUFOR: pobrane metadane trzymają się długo, więc nowo "
                 "opublikowana wersja „nie istnieje”, dopóki nie odświeży się pamięci podręcznej. "
                 "Czwarta: brak UPRAWNIEŃ do prywatnego kanału (wygasły TOKEN albo brak "
                 "POŚWIADCZEŃ). Rozdzielenie: sprawdzić listę skonfigurowanych źródeł, potem "
                 "wersję i flagę wersji wstępnej, na końcu wyczyścić bufor i przywrócić pakiety."
             ),
             expect="Złe źródło, wersja przedpublikacyjna, bufor metadanych, brak uprawnień do kanału.")
]


def fill() -> None:
    register(_T)

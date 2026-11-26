"""wzorce-h-adapter-ukrywa-semantyke — Wzorce: adapter, który ukrył różnicę indeksowania (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-h-adapter-ukrywa-semantyke", domain="wzorce",
             difficulty=3, tags=["edge"],
             title="Wzorce: adapter, który ukrył różnicę indeksowania (H)",
             prompt=(
                 "Zespół opakował bibliotekę zewnętrzną we własny adapter, żeby „mieć jedno API”. "
                 "Biblioteka zwraca strony numerowane od 1, a reszta systemu liczy strony od 0. "
                 "Adapter przepisuje `offset` na `page` bez konwersji. Testy jednostkowe przechodzą, "
                 "w produkcji pierwsza strona wyników jest pusta, a ostatni rekord nigdy nie "
                 "wychodzi. Wyjaśnij, jaki obowiązek adaptera został złamany."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["semantyk", "znaczen", "kontrakt"],
                 ["konwersj", "przelicz", "tłumacz", "tlumacz", "mapuj", "mapowan"],
                 ["page = offset + 1", "offset + 1", "1-based", "od jedynki", "zero-based", "od zera"],
                 ["off-by-one", "przesunię", "przesuniecie", "o jeden"],
                 ["granic", "brzegow", "skrajn"],
             ]),
             solution=(
                 "Adapter ma jeden obowiązek: przetłumaczyć SEMANTYKĘ jednego świata na drugi, a "
                 "nie tylko nazwy metod. Tutaj świat zewnętrzny liczy strony OD 1, a wewnętrzny "
                 "OD 0, więc adapter musi wykonać KONWERSJĘ (page = offset + 1), a nie przepisać "
                 "wartość. Bez tego powstaje klasyczny błąd OFF-BY-ONE: `offset` 0 trafia jako "
                 "strona 0, której biblioteka nie zna i zwraca pustkę, a przy ostatniej stronie "
                 "adapter prosi o stronę o JEDEN za wcześnie — ostatnia strona nie jest żądana. "
                 "Testy przeszły, bo sprawdzały tylko to, co da się zaobserwować w środku "
                 "zakresu, i nie dotykały GRANIC (pierwsza i ostatnia strona) ani pustego "
                 "wyniku. To sedno problemu: adapter ukrywa różnicę, więc nikt już nie pamięta, "
                 "że ona istnieje — kontrakt wygląda identycznie, a znaczenie parametru jest "
                 "inne. Co powinno być w adapterze: jawna KONWERSJA indeksu, obsługa wartości "
                 "BRZEGOWYCH (offset 0, ostatnia strona, lista krótsza niż strona), udokumentowany "
                 "KONTRAKT („offset liczony od 0, `null` gdy brak danych”) i testy na granicach. "
                 "Reguła ogólna: adapter bez konwersji semantyki to nie adapter, a zmiana nazw — "
                 "i właśnie dlatego bywa groźniejszy niż brak adaptera."
             ),
             expect="Adapter musi przetłumaczyć semantykę (1-based vs 0-based), nie tylko nazwy; "
                    "błąd off-by-one na granicach.")
]


def fill() -> None:
    register(_T)

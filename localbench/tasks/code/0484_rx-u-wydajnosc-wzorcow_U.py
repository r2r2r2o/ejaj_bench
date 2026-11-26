"""rx-u-wydajnosc-wzorcow — Regex: przyspieszenie walidacji w pętli

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-wydajnosc-wzorcow", domain="regex", difficulty=5,
             title="Regex: przyspieszenie walidacji w pętli",
             prompt=(
                 "Ten sam wzorzec jest używany do sprawdzenia milionów krótkich napisów i staje się "
                 "wąskim gardłem. Opisz, gdzie traci się czas i co zmienić."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kompilacj", "compile", "skompiluj", "raz"],
                 ["keš", "cache", "wielokrotn", "przy każdym"],
                 ["klasa", "znaków", "zakres", "zakresow"],
                 ["alternatyw", "gałęzi", "drzew", "prefiks"],
                 ["zakotwic", "od początku", "bez skanowania"],
                 ["mniej", "wcześniejsz", "odrzuc", "tanio"],
             ]),
             solution=(
                 "Pierwsza strata: wzorzec jest KOMPILOWANY od nowa PRZY KAŻDYM wywołaniu zamiast "
                 "RAZ — trzeba go SKOMPILOWAĆ na zewnątrz pętli albo trzymać w KEŠU. Druga: zbyt "
                 "ogólne KLASY ZNAKÓW i kropka; zawężenie ZAKRESÓW zmniejsza liczbę ścieżek. "
                 "Trzecia: ALTERNATYWY sprawdzane po kolei — warto uporządkować GAŁĘZIE tak, by "
                 "najczęstsza była pierwsza, albo zamienić je na klasę znaków. Czwarta: brak "
                 "ZAKOTWICZENIA każe silnikowi SKANOWAĆ każdą pozycję, a przy walidacji całości "
                 "wystarczy sprawdzić początek. Piąta, najskuteczniejsza: ODRZUCAĆ tanio i "
                 "WCZEŚNIEJ — długość, dozwolone znaki — zanim w ogóle uruchomi się wzorzec."
             ),
             expect="Kompilacja raz, zawężone klasy, zakotwiczenie, wczesne odrzucanie.")
]


def fill() -> None:
    register(_T)

"""cs-v-kontener-di-cykl — C#: cykl w DI (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-kontener-di-cykl", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: cykl w DI (very hard)",
             prompt=(
                 "Aplikacja nie startuje: kontener DI zgłasza cykl zależności. Jakie są przyczyny "
                 "i jak przerwać cykl bez łamania architektury?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cykl", "cycle", "cykliczn", "pętl", "petl"],
                 ["konstruktor", "ctor", "wtrysk przez konstruktor", "zależność w konstruktorze"],
                 ["Lazy", "Func<", "fabryk", "delegat", "odrocz"],
                 ["interfejs", "rozdziel", "rozbij", "pośredni", "posredni", "wydziel"],
                 ["scoped", "transient", "singleton", "czas życia", "czas zycia", "lifetime"],
                 ["service locator", "IServiceProvider", "antywzorc", "antywzorec", "unikaj"],
             ]),
             solution=(
                 "Cykl oznacza, że A potrzebuje B w KONSTRUKTORZE, a B potrzebuje A — kontener nie "
                 "potrafi zbudować żadnego. Przerwanie: WYDZIELIĆ wspólną część do trzeciego "
                 "interfejsu, ROZBIĆ klasę albo ODROCZYĆ zależność (`Lazy<T>`, `Func<T>`, "
                 "fabryka), żeby jedno z nich powstało później. Trzeba też sprawdzić CZAS ŻYCIA: "
                 "singleton łapiący scoped to inny, często spotykany błąd konfiguracji. Nie "
                 "obchodzić tego przez `IServiceProvider` w środku klasy — to SERVICE LOCATOR, "
                 "antywzorzec, który chowa zależności."
             ),
             expect="Cykl = wzajemne zależności w konstruktorach; rozbij/wydziel lub Lazy/Func; sprawdź lifetime.")
]


def fill() -> None:
    register(_T)

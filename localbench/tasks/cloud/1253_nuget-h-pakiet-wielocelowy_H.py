"""nuget-h-pakiet-wielocelowy — NuGet: biblioteka działa w jednym projekcie, nie działa w innym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-h-pakiet-wielocelowy", domain="nuget", difficulty=3,
             tags=["edge", "statyczna"],
             title="NuGet: biblioteka działa w jednym projekcie, nie działa w innym",
             prompt=(
                 "Ta sama biblioteka kompiluje się w projekcie nowszym, a w starszym brakuje "
                 "typów. Wyjaśnij, co decyduje o tym, jaka zawartość pakietu jest używana, i jak "
                 "przygotować pakiet dla wielu środowisk."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["grupa", "target", "framework", "docelow", "docelowych", "cel", "moniker"],
                 ["wybór", "wybor", "najbliższ", "najblizsz", "dopasowan", "kompatybiln", "zgodn"],
                 ["katalog", "folder", "lib", "struktura", "podkatalog", "assets"],
                 ["wspóln", "wspoln", "częśc", "czesc", "wielu", "kilku", "wariant"],
             ]),
             solution=(
                 "Pakiet zawiera zawartość w GRUPACH według docelowego środowiska; narzędzie "
                 "wybiera grupę NAJLEPIEJ DOPASOWANĄ do celu projektu. Projekt starszy dostaje "
                 "inną grupę niż nowszy — i jeśli ta grupa nie ma danego typu, kompilacja pada, "
                 "choć „pakiet jest przecież ten sam”. Struktura: osobne KATALOGI dla każdego "
                 "celu, ze wspólną CZĘŚCIĄ kodu dla kompilacji warunkowej; w metadanych pakietu "
                 "zadeklarowane docelowe środowiska. Zasady: nie publikować grup, których się nie "
                 "testuje; dla starszych celów świadomie ograniczać funkcje (albo w ogóle ich nie "
                 "wspierać); sprawdzać, czy wspólna część nie używa API dostępnego tylko w "
                 "nowszych wersjach — kompilacja warunkowa musi to rozdzielać."
             ),
             expect="Grupy według docelowego środowiska i najbliższe dopasowanie; osobne katalogi, wspólna część, testować każdą grupę.")
]


def fill() -> None:
    register(_T)

"""nuget-v-central-package — NuGet: wersja pakietu nadpisana przez inny projekt (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='nuget-v-central-package', domain='nuget',
             difficulty=4,
             tags=['statyczna'],
             title='NuGet: wersja pakietu nadpisana przez inny projekt (V)',
             prompt='Rozwiązanie ma wiele projektów i każdy deklaruje wersję tego samego pakietu. Budowanie przechodzi lokalnie, a na serwerze bierze się inna wersja. Jak to ujednolicić?',
             max_tokens=950,
             evaluator=must_have([
                 ['central', 'directory.packages.props', 'zarządzanie wersjami'],
                 ['managepackagesversionscentrally', 'centrally'],
                 ['rozjazd', 'najwyższą', 'najwyzsza', 'najbliższą', 'najblizsza'],
                 ['directory.packages.props', 'managepackageversionscentrally'],
             ]),
             solution='Wersje pakietów są przenoszone do jednego pliku (Directory.Packages.props) i zarządzane CENTRALNIE: projekt deklaruje tylko użycie pakietu, a wersja jest w JEDNYM miejscu dla WSZYSTKICH PROJEKTÓW. Włącza to właściwość ManagePackageVersionsCentrally. Wcześniej każdy projekt mógł mieć własną WERSJĘ, a NuGet wybierał najwyższą albo najbliższą — stąd rozjazd między maszyną a serwerem. Dodatkowo warto pilnować pliku blokady (lock file) i przywracania z niego, żeby wersje były odtwarzalne. Efekt: konflikt wersji przestaje być możliwy, a podniesienie wersji to jedna zmiana w jednym pliku, widoczna w przeglądzie kodu.',
             expect='Wersje pakietów są przenoszone do jednego pliku (Directory.Packages.props) i zarządzane CENTRALNIE: projekt deklaruje tylko użycie pakietu, a wersja jest w JEDNYM miejscu dla WSZYSTKICH PROJEKTÓW.')
]


def fill() -> None:
    register(_T)

"""azure-u-awaria-strefy — Azure: plan na utratę całej strefy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-u-awaria-strefy", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: plan na utratę całej strefy",
             prompt=(
                 "System ma działać mimo utraty całej strefy dostępności. Opisz plan i wskaż, "
                 "które elementy planu i tak zawiodą, jeśli projektowano je przy założeniu "
                 "jednej strefy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["stref", "zone", "strefy dostępnoś", "strefy dostepnos"],
                 ["region", "pary regionów", "drugi region", "geograficzn", "replikacj"],
                 ["przełączen", "przelaczen", "failover", "przejęc", "przejec", "ruch"],
                 ["quota", "limit", "pojemnośc", "pojemnosc", "zapas", "rezerw"],
                 ["zależnośc", "zaleznos", "wspóln", "wspoln", "element wspólny", "punkt awarii"],
             ]),
             solution=(
                 "Plan: rozłożyć instancje na co najmniej trzy STREFY, postawić REPLIKĘ w DRUGIM "
                 "REGIONIE i mieć przygotowane PRZEŁĄCZENIE ruchu (routing/health checks). Ale "
                 "plan obroni się tylko wtedy, gdy usunięto zależności wspólne. Co i tak zawiedzie "
                 "przy projekcie „na jedną strefę”: (1) stan trzymany na dysku przypiętym do "
                 "strefy — dane znikają razem z nią; (2) usługa, która nie jest strefowo "
                 "odporna, bo wybrano wariant strefowy tylko z nazwy; (3) ELEMENTY WSPÓLNE — "
                 "jeden rejestr, jedno centrum tożsamości, jeden adres wejściowy: awaria strefy "
                 "zabiera całość mimo trzech kopii aplikacji; (4) ZAPAS POJEMNOŚCI — po "
                 "przełączeniu druga strona musi udźwignąć cały ruch, a LIMITY/kwoty na konto "
                 "liczyły się na jeden region. Dlatego plan testuje się realnym wyłączeniem "
                 "strefy, nie dokumentem."
             ),
             expect="Strefy + region + przełączenie; zawodzą stan przypięty do strefy, elementy wspólne i kwoty.")
]


def fill() -> None:
    register(_T)

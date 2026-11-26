"""wpf-h-binding-null — WPF: powiązanie nie działa i nie ma błędu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wpf-h-binding-null", domain="wpf", difficulty=3,
             tags=["edge", "statyczna"],
             title="WPF: powiązanie nie działa i nie ma błędu",
             prompt=(
                 "Widok jest powiązany z właściwością, ale nic się nie pokazuje, a aplikacja nie "
                 "zgłasza wyjątku. Wyjaśnij, jak ustalić, dlaczego powiązanie nie dostarcza "
                 "danych, i jakie są najczęstsze przyczyny."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["śledzen", "sledzen", "diagnostyk", "poziom", "log", "wyjści", "wyjsc"],
                 ["ścieżk", "sciez", "nazw", "literówk", "literowk", "wielk", "wlasciwosc"],
                 ["kontekst", "datacontext", "źródł", "zrodl", "ustawion", "dziedziczon"],
                 ["tryb", "binding", "domyśln", "oneway", "twoway", "powiadomien"],
             ]),
             solution=(
                 "Powiązania nie rzucają wyjątków, tylko piszą DIAGNOSTYKĘ do LOGU/WYJŚCIA "
                 "debugowania na określonym POZIOMIE ŚLEDZENIA — to pierwsze miejsce, gdzie widać "
                 "przyczynę. Najczęstsze: (1) zła ŚCIEŻKA/NAZWA (LITERÓWKA, inna wielkość liter "
                 "przy błędzie w nazwie) albo właściwość niepubliczna; (2) brak KONTEKSTU/ŹRÓDŁA — "
                 "nie ustawiony lub nadpisany niżej w drzewie, mimo DZIEDZICZENIA; (3) właściwość "
                 "nie istnieje w chwili wiązania; (4) TRYB wiązania i brak POWIADOMIEŃ. Praktyka: "
                 "włączyć śledzenie wiązań w konfiguracji, sprawdzić wynik diagnostyki, potem "
                 "kolejno źródło, ścieżkę i tryb. Wniosek: „ciche” wiązanie jest ciche tylko do "
                 "momentu włączenia diagnostyki."
             ),
             expect="Śledzenie wiązań w logu/wyjściu; typowe: zła ścieżka/nazwa, brak DataContext, tryb i powiadomienia.")
]


def fill() -> None:
    register(_T)

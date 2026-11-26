"""soap-h-naglowek-wszechobecny — SOAP: powtarzanie tego samego parametru w każdym wywołaniu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-h-naglowek-wszechobecny", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: powtarzanie tego samego parametru w każdym wywołaniu",
             prompt=(
                 "W każdym żądaniu trzeba dokładać ten sam numer klienta i czas wykonania, a te "
                 "fragmenty są rozsiane po kodzie. Wyjaśnij, do czego służy część komunikatu inna "
                 "niż dane operacji, i jak obsłużyć ją raz, w jednym miejscu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nagłów", "naglow", "header", "kopert", "metadan", "kontekst"],
                 ["powtarzan", "wspóln", "wspoln", "wielokrotn", "rutynow"],
                 ["przechwyt", "przechwytywacz", "warstw", "centraln", "fabryk"],
                 ["znacznik", "identyfikator", "korelacj", "podpis"],
             ]),
             solution=(
                 "KOPERTA ma NAGŁÓWEK i CIAŁO: w ciele idą dane operacji, a NAGŁÓWEK przenosi "
                 "METADANE wspólne dla wszystkich wywołań — UWIERZYTELNienie, PODPIS, ZNACZNIK "
                 "czasu, IDENTYFIKATOR korelacji, SESJĘ. Powtarzanie ich w kodzie dla każdej "
                 "operacji jest RUTYNOWE i podatne na błędy. Poprawnie: obsłużyć NAGŁÓWEK raz w "
                 "WARSTWIE (PRZECHWYTYWACZ/ filtry/ FABRYKA klienta), która dokłada go do "
                 "każdego żądania i ewentualnie podpisuje. Dzięki temu zmiana poświadczeń lub "
                 "formatu znacznika jest zmianą w jednym miejscu, a kod biznesowy zajmuje się "
                 "tylko danymi. Uwaga: część serwerów wymaga podpisu obejmującego także "
                 "nagłówki, więc warstwa musi to robić po ich złożeniu."
             ),
             expect="Nagłówek koperty niesie metadane wspólne; obsłużyć raz w warstwie przechwytującej.")
]


def fill() -> None:
    register(_T)

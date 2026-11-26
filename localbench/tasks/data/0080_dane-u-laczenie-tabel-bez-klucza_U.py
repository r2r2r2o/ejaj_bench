"""dane-u-laczenie-tabel-bez-klucza — Dane: złączenie, które mnoży wiersze (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-u-laczenie-tabel-bez-klucza", domain="dane", difficulty=5, tags=["edge"],
             title="Dane: złączenie, które mnoży wiersze (U)",
             prompt=(
                 "Raport łączy zamówienia z pozycjami i płatnościami. Suma wartości zamówień jest "
                 "zawyżona, a liczba wierszy większa niż liczba zamówień. Zapytanie wygląda "
                 "poprawnie: dwa `JOIN` po kluczu obcym. Wyjaśnij mechanizm i podaj poprawne "
                 "rozwiązanie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["wiele do wielu", "wiele-do-wielu", "kartezjańsk", "kartezjan", "mnoż", "mnoz",
                  "rozmnoż", "rozmnoz"],
                 ["jeden do wielu", "jeden-do-wielu", "kilka pozycji", "kilka płatności", "kilka platnosci",
                  "wielokrotn", "kombinacj"],
                 ["agregacj", "podzapytan", "podzapytanie", "grupowan", "grupowanie", "preagregow",
                  "najpierw policz"],
                 ["distinct", "rozłączn", "rozlaczn", "osobn", "osobne zapytani", "scal", "suma"],
                 ["duplikat", "zduplikowan", "podwójn", "podwojn", "liczb", "zawyż", "zawyzon", "zawyzen"],
             ]),
             solution=(
                 "Dwa złączenia „jeden do wielu” dają iloczyn: 3 pozycje i 2 płatności tworzą 6 "
                 "kombinacji, więc wartość zamówienia wchodzi do sumy 6 razy. To nie błąd kluczy, "
                 "tylko SKUTEK MNOŻENIA wierszy — efekt przypominający iloczyn KARTEZJAŃSKI w "
                 "obrębie jednego zamówienia (wielokrotność, a nie prawdziwa kartezjańskość). "
                 "Poprawki: (1) PREAGREGOWAĆ każdą tabelę z osobna (podzapytanie lub CTE z "
                 "GRUPOWANIEM po `order_id`), a potem złączyć gotowe sumy — jedna wartość na "
                 "zamówienie; (2) albo liczyć każdą metrykę osobnym zapytaniem i SCALIĆ wyniki; "
                 "(3) `DISTINCT` maskuje objaw, ale jest pułapką, jeśli pozycje naprawdę się "
                 "powtarzają. Rozpoznanie: porównaj liczbę WIERSZY wyniku z liczbą zamówień i "
                 "policz wartości bez złączeń — jeśli suma bez JOIN-ów jest mniejsza, to "
                 "DUPLIKATY, nie brak danych. Reguła: przy dwóch i więcej gałęziach „jeden do "
                 "wielu” zawsze agreguj przed złączeniem."
             ),
             expect="Dwa JOIN-y jeden-do-wielu mnożą wiersze (kombinacje); preagregacja każdej "
                    "gałęzi osobno, potem złączenie; DISTINCT to pułapka.")
]


def fill() -> None:
    register(_T)

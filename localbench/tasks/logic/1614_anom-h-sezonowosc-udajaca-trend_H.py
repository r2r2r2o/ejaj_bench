"""anom-h-sezonowosc-udajaca-trend — Anomalie: sezonowość udająca trend (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-h-sezonowosc-udajaca-trend", domain="anomalie", difficulty=3,
             tags=["edge"],
             title="Anomalie: sezonowość udająca trend (H)",
             prompt=(
                 "Sprzedaż rośnie z miesiąca na miesiąc od stycznia do grudnia. Ktoś ogłasza "
                 "„stały trend wzrostowy”. Wyjaśnij, dlaczego to może być błędny wniosek, "
                 "i co trzeba zrobić, żeby odróżnić trend od sezonowości."
             ),
             max_tokens=700,
             evaluator=must_have([
                 # „sezonowość" i „trend" są w treści zadania — punkt wymaga
                 # SPOSOBU rozstrzygnięcia i nazwy cyklu
                 ["cykl roczn", "cyklu roczn", "12 miesięcy", "12 miesiecy", "roczn cykl"],
                 ["rok do roku", "roku do roku", "ten sam miesiąc", "ten sam miesiac",
                  "w kolejnych latach", "porównać lata", "porownac lata"],
                 ["odsezonow", "desezon", "średnia ruchom", "srednia ruchom", "wyrównan", "wyrownan"],
                 ["jeden rok", "jednego roku", "w obrębie roku", "w obrebie roku", "za mało",
                  "nie wystarcza"],
             ]),
             solution=(
                 "Wzrost „miesiąc do miesiąca” w ciągu jednego roku to najczęściej SEZONOWOŚĆ "
                 "(cykl roczny), a nie TREND. Wiele zjawisk ma szczyt w grudniu i dołek w styczniu, "
                 "więc w obrębie jednego ROKU wykres zawsze rośnie — bez względu na to, czy "
                 "cokolwiek rośnie naprawdę. Rozstrzygnięcie wymaga porównania ROK DO ROKU (ten sam "
                 "MIESIĄC w kolejnych LATACH) albo ODSEZONOWIENIA: policzenia średniej ruchomej "
                 "12-MIESIĘCZNEJ czy odjęcia wskaźnika sezonowego. Dopiero po wyrównaniu widać, "
                 "czy TREND istnieje. Wniosek z jednego roku bez odniesienia to zgadywanie."
             ),
             expect="Wzrost w obrębie roku to zwykle sezonowość; porównanie rok do roku lub "
                    "odsezonowienie (średnia 12-miesięczna) pokazuje, czy trend istnieje.")
]


def fill() -> None:
    register(_T)

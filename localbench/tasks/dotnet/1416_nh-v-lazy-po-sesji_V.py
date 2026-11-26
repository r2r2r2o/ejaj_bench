"""nh-v-lazy-po-sesji — NHibernate: po zamknięciu sesji dane powiązane są niedostępne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-lazy-po-sesji", domain="nhibernate", difficulty=4,
             tags=["statyczna"],
             title="NHibernate: po zamknięciu sesji dane powiązane są niedostępne",
             prompt=(
                 "Po zamknięciu sesji próba odczytu powiązanej kolekcji kończy się wyjątkiem. "
                 "Wyjaśnij, dlaczego obiekt nadal istnieje, a dane nie, i jak to rozwiązać "
                 "poprawnie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["laz", "leniw", "lazy", "odrocz", "proxy", "pełnomocnik", "pelnomocnik", "zaślepk", "zaslepk"],
                 ["sesj", "kontekst", "zamkni", "zamkniet", "rozłącz", "rozlacz", "poza"],
                 ["zaciąg", "zaciag", "fetch", "eager", "przed zamknięciem", "przed zamknieciem", "wczytaj"],
                 ["projekcj", "dto", "model widoku", "model odczytu", "tylko potrzebn", "tylko potrzebne"],
             ]),
             solution=(
                 "Obiekt w pamięci to PEŁNOMOCNIK (proxy) zamiast prawdziwej kolekcji: zna "
                 "identyfikator i czeka na SESJĘ, żeby dociągnąć dane. Po ZAMKNIĘCIU sesji nie "
                 "ma już kontekstu, więc odczyt kończy się WYJĄTKIEM — obiekt istnieje, dane nie. "
                 "Rozwiązania, w kolejności jakości: (1) PROJEKCJA na model odczytu z tylko "
                 "potrzebnymi polami — najlepsze, bo nie zależy od leniwego ładowania i nie "
                 "ciągnie grafów; (2) ZACIĄGNIĘCIE powiązań PRZED zamknięciem sesji (fetch); "
                 "(3) wydłużenie zakresu sesji do całego żądania, ale to tylko odsuwa problem i "
                 "grozi leniwym ładowaniem w warstwie widoku. Nie należy „naprawiać” przez "
                 "wyłączanie leniwości globalnie, bo to zamienia problem w wydajnościowy."
             ),
             expect="Pełnomocnik czeka na sesję; projekcja na model odczytu albo zaciągnięcie przed zamknięciem.")
]


def fill() -> None:
    register(_T)

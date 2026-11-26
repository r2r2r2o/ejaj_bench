"""cs-v-ienumerable-odroczone — C#: zapytanie wykonuje się przy wyliczaniu, nie przy tworzeniu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cs-v-ienumerable-odroczone', domain='csharp',
             difficulty=4,
             tags=[],
             title='C#: zapytanie wykonuje się przy wyliczaniu, nie przy tworzeniu (V)',
             prompt='Zmienna z wynikiem zapytania jest tworzona raz, a wyliczana wielokrotnie w pętli. Liczba zapytań do bazy rośnie nieoczekiwanie, a raz wynik jest inny niż poprzednio. Co się dzieje?',
             max_tokens=950,
             evaluator=must_have([
                 ['odrocz', 'deferred', 'leniw', 'lazy', 'przy wyliczaniu'],
                 ['ienumerable', 'ienumerator', 'yield'],
                 ['tolist', 'toarray', 'materializ', 'zbuforow', 'wykonanie od razu'],
                 ['kilka razy', 'wielokrotn', 'każdym', 'kazdym', 'raz na iteracj'],
             ]),
             solution='Interfejs IEnumerable opisuje ZAPYTANIE, nie dane — wykonanie jest ODROCZONE do momentu wyliczania (foreach, Count, ToList). Dlatego ta sama zmienna wyliczona KILKA RAZY uruchamia zapytanie ponownie: stąd wiele rund do bazy, a jeśli dane zmieniły się między iteracjami, wynik jest inny. Naprawa: MATERIALIZACJA raz przez ToList albo ToArray, gdy wynik ma być użyty wielokrotnie — wtedy dane są zbuforowane i zapytanie idzie raz. Odwrotna pułapka: ToList wywołane wewnątrz pętli NIE pomaga, jeśli samo jest w środku iteracji — trzeba je wynieść przed pętlę. Uwaga też na wyliczanie po zamknięciu połączenia: odroczone zapytanie wykona się dopiero przy foreach i wtedy może już nie mieć kontekstu.',
             expect='Interfejs IEnumerable opisuje ZAPYTANIE, nie dane — wykonanie jest ODROCZONE do momentu wyliczania (foreach, Count, ToList).')
]


def fill() -> None:
    register(_T)

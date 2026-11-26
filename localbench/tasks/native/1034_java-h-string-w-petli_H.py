"""java-h-string-w-petli — Java: konkatenacja napisów w pętli (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='java-h-string-w-petli', domain='java', difficulty=3, tags=["edge"],
             title='Java: konkatenacja napisów w pętli (H)',
             prompt='Pętla s += "x" w 100 000 iteracji działa bardzo wolno. Co się dzieje pod spodem i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['stringbuilder', 'stringbuffer'],
                 ['nowy obiekt', 'nowy napis', 'niemutowaln', 'niezmienn', 'kopiowan'],
                 ['quadratic', 'kwadratow', 'o(n^2)', 'o(n²)', 'o(n2)'],
                 ['tochararray', 'join', 'append'],
             ]),
             solution='String w Javie jest NIEMUTOWALNY, więc s += "x” nie dopisuje znaku — tworzy NOWY obiekt napisu, kopiując CAŁĄ dotychczasową treść. W pętli n iteracji koszt to 1 + 2 + … + n, czyli złożoność KWADRATOWA O(n²), plus ogromna presja na garbage collector (100 000 niepotrzebnych obiektów). Rozwiązanie: StringBuilder (sb.append(...)) — jedna mutowalna tablica, koszt liniowy. StringBuffer jest jego wersją synchronizowaną (bezpieczną w wielu wątkach, ale wolniejszą). Kompilator czasem zamienia proste konkatenacje na StringBuilder, ale NIE w pętli złożonej z kilku zmiennych (od Javy 9 jest to StringConcatFactory, które w pętli też nie pomoże). Dodatkowa pułapka: String.join i Collectors.joining bywają lepsze czytelnością, a sb.setLength(0) pozwala ponownie użyć bufora.',
             expect='String jest niemutowalny — += kopiuje całą treść, co daje O(n²) i śmieci. Użyj StringBuilder z append.')
]


def fill() -> None:
    register(_T)

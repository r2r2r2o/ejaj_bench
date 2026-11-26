"""prawd-v-pierwsza-szostka — Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prawd-v-pierwsza-szostka', domain='prawdopodobienstwo',
             difficulty=4,
             tags=[],
             title='Prawdopodobieństwo: ile rzutów do pierwszej szóstki (V)',
             prompt='Rzucamy kostką aż wypadnie six. Ile rzutów wykonamy średnio i jakie jest prawdopodobieństwo, że potrzeba więcej niż trzy?',
             max_tokens=950,
             evaluator=must_have([
                 ['6', 'sześć', 'szesc'],
                 ['1/6', 'jedna szósta', 'jedna szosta', 'p = 1'],
                 ['(5/6)', '5/6', 'geometryczn', 'geometryczn'],
                 ['216', '125/216', '0,58', '58'],
             ]),
             solution='Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć. Prawdopodobieństwo, że potrzeba WIĘCEJ niż trzy rzuty, to prawdopodobieństwo trzech porażek z rzędu: (5/6)^3 = 125/216 ≈ 0,579, czyli około 58%. Warto zauważyć, że mediana jest mniejsza od średniej (4 rzuty): rozkład geometryczny jest silnie skośny, bo długie serie porażek ciągną średnią w górę. To wyjaśnia, dlaczego „średnio sześć” nie znaczy „zwykle sześć”.',
             expect='Rozkład liczby prób do pierwszego sukcesu jest GEOMETRYCZNY z p = 1/6, więc oczekiwana liczba rzutów to 1/p = 6 — średnio sześć.')
]


def fill() -> None:
    register(_T)

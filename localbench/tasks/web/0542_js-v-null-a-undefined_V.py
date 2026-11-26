"""js-v-null-a-undefined — JavaScript: null, undefined i porównanie luźne (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='js-v-null-a-undefined', domain='javascript',
             difficulty=4,
             tags=[],
             title='JavaScript: null, undefined i porównanie luźne (V)',
             prompt='Warunek sprawdza `x == null` i obejmuje dwa różne przypadki, a `x == 0` przepuszcza pusty tekst. Wyjaśnij reguły, które za tym stoją.',
             max_tokens=950,
             evaluator=must_have([
                 ['undefined'],
                 ['null'],
                 ['konwersj', 'przekształcen', 'przeksztalcen', 'rzutowan', 'koercj'],
                 ['ścisł', 'scisl', '==='],
             ]),
             solution='W JavaScript `null` i `undefined` to dwie różne wartości: UNDEFINED znaczy „brak wartości”, NULL znaczy „wartość świadomie pusta”. Porównanie luźne `==` wykonuje KONWERSJĘ typów, a specyfikacja mówi, że null i undefined są równe tylko sobie — dlatego `x == null` jest skrótem na „x jest null albo undefined” i to jedyny sensowny wyjątek od reguły. Dla pozostałych przypadków `==` sprowadza oba argumenty do liczby: pusty tekst staje się 0, więc `"" == 0` jest prawdą. Dlatego wszędzie indziej należy używać porównania ŚCISŁEGO `===`, które nie zmienia typów. Reguła praktyczna: `== null` dopuszczalne, `==` w każdym innym miejscu — nie.',
             expect='W JavaScript `null` i `undefined` to dwie różne wartości: UNDEFINED znaczy „brak wartości”, NULL znaczy „wartość świadomie pusta”.')
]


def fill() -> None:
    register(_T)

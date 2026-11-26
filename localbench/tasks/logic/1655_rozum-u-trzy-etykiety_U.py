"""rozum-u-trzy-etykiety — Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rozum-u-trzy-etykiety', domain='rozumowanie',
             difficulty=5,
             tags=[],
             title='Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)',
             prompt='Są trzy pudełka: jedno z samymi jabłkami, jedno z samymi pomarańczami, jedno z jednymi i drugimi. Wszystkie trzy etykiety są błędne. Wolno wyjąć jeden owoc z jednego pudełka. Z którego pudełka wyjąć i jak po tym jednym owocu ustalić zawartość wszystkich trzech?',
             max_tokens=1100,
             evaluator=must_have([
                 ['jabłka i pomarańcze', 'jablka i pomarancze', 'mieszanki', 'mieszanka'],
                 ['wystarczy jeden', 'jeden owoc rozstrzyga', 'rozstrzyga'],
                 ['na pewno nie ma mieszanki', 'nie ma mieszanki', 'na pewno', 'wyłącznie jabłka'],
                 ['bezpieczeństw', 'bezpieczenstw', 'pewność', 'pewnosc', 'rozstrzyga'],
             ]),
             solution='Owoc trzeba wyjąć z pudełka oznaczonego JABŁKA I POMARAŃCZE. Ponieważ wszystkie etykiety są BŁĘDNE, w tym pudełku na pewno NIE ma mieszanki — są w nim wyłącznie jabłka albo wyłącznie pomarańcze. Jeden owoc rozstrzyga: jeśli wyjmiemy jabłko, to pudełko zawiera same jabłka. Wtedy pudełko z etykietą „pomarańcze” nie może zawierać pomarańczy (etykieta błędna) ani samych jabłek (te już są) — więc jest to MIESZANKA, a pudełko z etykietą „jabłka” zawiera same pomarańcze. Wystarczy JEDEN owoc, bo etykiety mówią, czego w pudełku NIE MA. Wybór innego pudełka nie daje tej pewności: w pudełku „jabłka” mogą być same pomarańcze albo mieszanka, więc jeden owoc nie rozstrzyga, a w „pomarańczach” analogicznie. Kluczem jest pudełko, którego etykieta wyklucza dwie możliwości naraz.')
]


def fill() -> None:
    register(_T)

"""c-v-printf-znak — C: printf czyta znak jako liczbę (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='c-v-printf-znak', domain='c',
             difficulty=4,
             tags=[],
             title='C: printf czyta znak jako liczbę (V)',
             prompt='Funkcja wypisuje dla litery ogromną liczbę zamiast znaku. Kod jest poprawny składniowo. Co jest przyczyną i jak to naprawić?',
             max_tokens=950,
             evaluator=must_have([
                 ['%c', '%d', 'specyfikator', 'format'],
                 ['promocj', 'promocja', 'int', 'rzutowan', 'konwersj'],
                 ['char', 'pojedynczego znaku'],
                 ['bit znaku', 'rozszerza się', 'rozszerza sie'],
             ]),
             solution='Przyczyna: niezgodność SPECYFIKATORA formatu z typem argumentu. `%d` oczekuje int, a przekazano char — wtedy następuje PROMOCJA do int i wypisywany jest KOD ZNAKU, a nie sam znak; przy `char` ze znakiem wartość dodatkowo rozszerza się zachowując bit znaku, co daje dziwne, ogromne liczby. Poprawnie: `%c` dla pojedynczego znaku, `%d` tylko wtedy, gdy naprawdę chcemy kodu. Uwaga na drugą stronę pułapki: `%c` z argumentem int wypisze znak o takim kodzie, a nie liczbę. Dlatego warto włączyć ostrzeżenia (-Wformat) i pilnować, by specyfikator odpowiadał typowi — w C kompilator sprawdza to tylko przy znanych prototypach.',
             expect='Przyczyna: niezgodność SPECYFIKATORA formatu z typem argumentu.')
]


def fill() -> None:
    register(_T)

"""cpp-v-nrvo-a-move — C++: std::move blokuje optymalizację zwrotu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-v-nrvo-a-move', domain='cpp',
             difficulty=4,
             tags=[],
             title='C++: std::move blokuje optymalizację zwrotu (V)',
             prompt='Funkcja zwraca duży obiekt; po dopisaniu std::move w instrukcji return program zwolnił zamiast przyspieszyć. Dlaczego?',
             max_tokens=950,
             evaluator=must_have([
                 ['nrvo', 'rvo', 'elizj', 'elision', 'optymalizacj zwrotu', 'optymalizacja zwrotu'],
                 ['przeniesienie', 'przenoszen', 'rvalue'],
                 ['kopia', 'kopiow', 'kopiowan'],
                 ['lokalnej zmiennej', 'return obj', 'bez move'],
             ]),
             solution='Kompilator stosuje ELIZJĘ (RVO/NRVO): obiekt wynikowy jest budowany bezpośrednio w miejscu docelowym, bez kopii i bez przenoszenia. Gdy w instrukcji RETURN napiszesz std::move(obj), zamieniasz nazwę zmiennej na wyrażenie rvalue — a elizja wymaga właśnie nazwy, więc optymalizacja przestaje być możliwa i zamiast zera operacji powstaje PRZENIESIENIE, a przy typie bez przenoszenia — KOPIA. To jedna z niewielu sytuacji, w których std::move szkodzi. Reguła: przy zwracaniu lokalnej zmiennej pisz `return obj;`, bez move. std::move ma sens, gdy naprawdę chcesz oddać zasób z obiektu, który dalej istnieje.',
             expect='Kompilator stosuje ELIZJĘ (RVO/NRVO): obiekt wynikowy jest budowany bezpośrednio w miejscu docelowym, bez kopii i bez przenoszenia.')
]


def fill() -> None:
    register(_T)

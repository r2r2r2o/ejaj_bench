"""cpp-u-shared-ptr-cycle — C++: cykl w `shared_ptr` nie zwalnia pamięci (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-u-shared-ptr-cycle', domain='cpp',
             difficulty=5,
             tags=[],
             title='C++: cykl w `shared_ptr` nie zwalnia pamięci (U)',
             prompt='Dwa obiekty trzymają się nawzajem przez `shared_ptr`. Po zniszczeniu „głównego” obiektu pamięć nie wraca, choć destruktory nie są wołane. Wyjaśnij mechanizm i wskaż poprawkę.',
             max_tokens=1100,
             evaluator=must_have([
                 ['cykl', 'obieg', 'pętla', 'petla'],
                 ['licznik', 'odwołań', 'odwolan', 'reference'],
                 ['wyciek', 'nie zwalnia', 'nie niszcz', 'nigdy nie'],
                 ['weak_ptr', 'weak', 'słab', 'slab'],
             ]),
             solution='Shared_ptr zwalnia obiekt, gdy LICZNIK ODWOŁAŃ (reference) spadnie do zera. W CYKLU (OBIEG, PĘTLA) dwa obiekty trzymają się nawzajem, więc licznik każdego z nich NIGDY NIE spada do zera: utrata zewnętrznego uchwytu („głównego” wskaźnika) NIE NISZCZY węzłów cyklu — pamięć NIE WRACA (WYCIEK), a węzły żyją dalej. Destruktory się nie wykonują, bo niszczenie jest właśnie konsekwencją zejścia licznika. Poprawka: skierować jedną stronę cyklu na WEAK_PTR (SŁABY wskaźnik), który nie zwiększa licznika i pozwala obiektowi zniknąć — drugi obiekt dowiaduje się o tym przez wygaśnięcie (expired/lock). Reguła projektowa: relacja „posiada” przez shared_ptr, a relacja „obserwuje” (albo wsteczna) przez weak_ptr. Jeśli cykl jest nieunikniony, można też przerwać go jawnie w destruktorze właściciela, póki węzły są osiągalne, lub przekazać właścicielstwo struktury bez cykli. Cykle w shared_ptr to jeden z najczęstszych wycieków w nowoczesnym C++.')
]


def fill() -> None:
    register(_T)

"""logika-u-kwantyfikatory — Logika: kolejność kwantyfikatorów (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='logika-u-kwantyfikatory', domain='logika',
             difficulty=5,
             tags=[],
             title='Logika: kolejność kwantyfikatorów (U)',
             prompt='Zdania „dla każdego ucznia istnieje nauczyciel, który go uczy” i „istnieje nauczyciel, który uczy każdego ucznia” wyglądają podobnie. Wskaż różnicę i podaj, kiedy pierwsze jest prawdziwe, a drugie fałszywe.',
             max_tokens=1100,
             evaluator=must_have([
                 ['kolejnoś', 'kolejnosc', 'kolejność kwantyfikatorów', 'kolejnosc kwantyfikatorow'],
                 ['∀∃', 'dla każdego istnieje', 'każdy ma swojego', 'kazdy ma swojego'],
                 ['∃∀', 'istnieje dla każdego', 'jeden nauczyciel', 'ten sam nauczyciel'],
                 ['silniejsz', 'slabsz', 'słabsze', 'slabsze', 'pociąga', 'pociaga', 'wynika'],
             ]),
             solution='Różnica jest w KOLEJNOŚCI KWANTYFIKATORÓW. Pierwsze zdanie: dla każdego ucznia istnieje nauczyciel — każdy uczeń ma SWOJEGO, ale różni uczniowie mogą mieć różnych nauczycieli (∀∃). Drugie: istnieje JEDEN nauczyciel, TEN SAM dla wszystkich (∃∀). Drugie jest SILNIEJSZE: pociąga pierwsze, ale nie odwrotnie. Dlatego sytuacja szkolna może spełniać pierwsze (każdy ma jakiegoś nauczyciela), a nie spełniać drugiego (nie ma jednej osoby uczącej wszystkich) — i tylko wtedy drugie jest fałszywe. W logice kolejność kwantyfikatorów zmienia znaczenie, a nie tylko styl.')
]


def fill() -> None:
    register(_T)

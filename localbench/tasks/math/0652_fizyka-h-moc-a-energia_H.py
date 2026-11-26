"""fizyka-h-moc-a-energia — Fizyka: moc a energia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='fizyka-h-moc-a-energia', domain='fizyka', difficulty=3, tags=["edge"],
             title='Fizyka: moc a energia (H)',
             prompt='Dwa silniki wykonują tę samą pracę: pierwszy w 2 s, drugi w 10 s. Który ma większą moc i ile razy? Co można powiedzieć o wykonanej pracy?',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć razy', 'piec razy', '5 razy', 'pięciokrotnie', 'pieciokrotnie'],
                 ['pierwszy silnik', 'silnik pierwszy', 'pierwszy ma'],
                 ['praca jest ta sama', 'ta sama praca', 'ta sama (to założenie', 'to założenie zadania'],
                 ['dżul', 'dzul', 'wat', 'praca przez czas', 'praca / czas'],
             ]),
             solution='Praca jest TA SAMA (to założenie zadania), a moc to praca przez czas (P = W/t). Pierwszy silnik: W/2, drugi: W/10 — PIERWSZY ma więc PIĘĆ RAZY większą moc (10/2 = 5). Jednostki: praca w DŻULACH, moc w WATACH (1 W = 1 J/s). Pułapka potoczna: „mocniejszy silnik wykona więcej pracy” — nie, mocniejszy wykona tę samą pracę SZYBCIEJ. Drugą stroną jest sprawność: silnik o większej mocy nie musi być sprawniejszy — moc mówi o tempie, sprawność o stratach.',
             expect='Pierwszy ma 5× większą moc (P = W/t przy tej samej pracy). Praca jest identyczna; moc mówi o tempie, nie o ilości pracy.')
]


def fill() -> None:
    register(_T)

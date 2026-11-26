"""algorytmika-h-zachlanne-nie-optymalne — Algorytmika: zachłanność nie jest optymalna (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.answer_fields import answer_fields
import re

def _kontrprzyklad_monet(text: str, reference: str = '') -> tuple[float, str]:
    import re

    fields = answer_fields(text, ('kwota', 'zachlannie', 'lepiej'))
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    amount = fields.get('kwota', '')
    if not re.fullmatch(r'[0-9]{1,3}', amount) or not 1 <= int(amount) <= 100:
        return 0.0, 'brak kwoty z zakresu 1–100'

    def coins(field):
        value = fields.get(field, '')
        if not re.fullmatch(r'[134](?:\s*[+,]\s*[134]){0,99}', value):
            return []
        return [int(coin) for coin in re.findall(r'[134]', value)]

    total = int(amount)
    remainder = total
    greedy = []
    for coin in (4, 3, 1):
        count, remainder = divmod(remainder, coin)
        greedy.extend([coin] * count)
    greedy_ok = sorted(coins('zachlannie')) == sorted(greedy)
    better = coins('lepiej')
    better_ok = sum(better) == total and len(better) < len(greedy)
    return 0.5 * (greedy_ok + better_ok), f'zachłanny={greedy_ok} | mniej monet={better_ok}'

_T: list[Task] = [
    Task(key='algorytmika-h-zachlanne-nie-optymalne', domain='algorytmika', difficulty=3, tags=["edge"],
             title='Algorytmika: zachłanność nie jest optymalna (H)',
             prompt='Masz nieograniczoną liczbę monet o nominałach 1, 3 i 4. Znajdź dowolną całkowitą kwotę od 1 do 100, dla której wybieranie za każdym razem największej monety nieprzekraczającej reszty daje więcej monet niż inny rozkład. Podaj trzy linie: `Kwota: <liczba>`, `Zachłannie: <nominały>`, `Lepiej: <nominały>`. Wypisz każdą monetę osobno; nominały oddziel plusami albo przecinkami.',
             max_tokens=900,
             evaluator=_kontrprzyklad_monet,
             solution='Kwota: 6\nZachłannie: 4 + 1 + 1\nLepiej: 3 + 3')
]


def fill() -> None:
    register(_T)

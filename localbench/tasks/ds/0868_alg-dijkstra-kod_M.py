"""alg-dijkstra-kod — Algorytmy: Dijkstra (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="alg-dijkstra-kod", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: Dijkstra (kod)",
         prompt=("Napisz `dijkstra(graph, start)`, która dla słownika sąsiedztwa (wagi dodatnie) zwraca "
                 "słownik najkrótszych odległości do wszystkich osiągalnych wierzchołków. Zwróć kod w ```python."),
         max_tokens=1000, kind="code",
         test_code="""
def _test():
    g = {'A': {'B': 4, 'C': 1}, 'C': {'B': 2, 'D': 5}, 'B': {'D': 1}, 'D': {'E': 3}, 'E': {}}
    assert dijkstra(g, 'A') == {'A': 0, 'B': 3, 'C': 1, 'D': 4, 'E': 7}, dijkstra(g, 'A')
    assert dijkstra({'X': {}}, 'X') == {'X': 0}
    g2 = {'A': {'B': 10}, 'B': {'A': 1}}
    assert dijkstra(g2, 'A') == {'A': 0, 'B': 10}
    mixed = {'S': {1: 1, 'T': 1}, 1: {}, 'T': {}}
    assert dijkstra(mixed, 'S') == {'S': 0, 1: 1, 'T': 1}
    tied = {'S': {(1,): 2, 'A': 2}, (1,): {'Z': 2}, 'A': {'Z': 1}}
    assert dijkstra(tied, 'S') == {'S': 0, (1,): 2, 'A': 2, 'Z': 3}
    print('PASS')

_test()
""",
         solution="""
import heapq
from itertools import count


def dijkstra(graph, start):
    dist = {start: 0}
    sequence = count()
    pq = [(0, next(sequence), start)]
    while pq:
        d, _, u = heapq.heappop(pq)
        if d > dist.get(u, float('inf')):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                heapq.heappush(pq, (nd, next(sequence), v))
    return dist
""")
]


def fill() -> None:
    register(_T)

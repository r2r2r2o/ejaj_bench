"""Algorytmika: złożoność, wyszukiwanie, sortowanie, grafy, programowanie dynamiczne, chciwość.

Zadania `kind="code"` mają testy wykonywane realnie w piaskownicy; pozostałe — deterministyczne
evaluatory liczbowe/słowne. Wszystkie wzorce policzone niezależnie.
"""
from __future__ import annotations

from . import Task, register
from ._ext import has_num, kw, seq, seq_eval

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    # ------------------------------------------------------- złożoność / teoria
    Task(key="alg-binary-search-porownania", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: ile porównań w wyszukiwaniu binarnym",
         prompt=("Ile maksymalnie porównań wykona wyszukiwanie binarne w posortowanej tablicy 1000 elementów? "
                 "Format: `Porównania: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(10, 1e-9, ["log", "porówna", "porowna"]),
         expect="Porównania: 10 — log₂(1000) ≈ 9,97, więc trzeba 10 kroków."),
    Task(key="alg-notacja-o", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: notacja O — sortowania",
         prompt=("Podaj złożoność średnią: (a) sortowanie bąbelkowe, (b) sortowanie przez scalanie, "
                 "(c) wyszukiwanie w tablicy nieposortowanej. Format: `a: O(...), b: O(...), c: O(...)`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _big_o(t),
         expect="a: O(n²), b: O(n log n), c: O(n)."),
    Task(key="alg-master-theorem", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: rekurencja T(n) = 2T(n/2) + n",
         prompt=("Rozwiąż rekurencję T(n) = 2·T(n/2) + n (T(1) = 1). Podaj klasę złożoności. "
                 "Format: `T(n) = O(...)`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _master(t),
         expect="T(n) = O(n log n) — na każdym z log n poziomów suma pracy wynosi n."),
    Task(key="alg-onp", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: notacja odwrotna (ONP)",
         prompt=("Oblicz wyrażenia w ONP: (1) `3 4 + 5 *`, (2) `6 2 / 3 +`. Format: `1) X, 2) Y`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _rpn(t),
         expect="1) 35, 2) 6 ((3+4)·5; 6/2+3)."),
    Task(key="alg-plecak-has_num", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: problem plecaka (0/1)",
         prompt=("Plecak o pojemności 7. Przedmioty (waga, wartość): (1,1), (3,4), (4,5), (5,7). "
                 "Podaj maksymalną wartość i które przedmioty wybierasz. Format: `Wartość: X, przedmioty: ...`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _knapsack(t),
         expect="Wartość: 9 — przedmioty (3,4) i (4,5): waga 7, wartość 9."),
    Task(key="alg-lis-dlugosc", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: najdłuższy rosnący podciąg",
         prompt=("Dla ciągu [10, 9, 2, 5, 3, 7, 101, 18] podaj długość najdłuższego ściśle rosnącego "
                 "podciągu. Format: `Długość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(4, 1e-9, ["długoś", "dlugos", "podciąg", "podciag"]),
         expect="Długość: 4 — np. 2, 3, 7, 101 (lub 2, 3, 7, 18)."),
    Task(key="alg-levenshtein", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: odległość edycyjna",
         prompt=("Jaka jest odległość Levenshteina między `kitten` i `sitting` (wstawienie/usunięcie/zamiana "
                 "znaku = 1)? Format: `Odległość: <liczba>`."),
         max_tokens=300,
         evaluator=has_num(3, 1e-9, ["odległoś", "odleglos", "edycyjn"]),
         expect="Odległość: 3 (k→s, e→i, +g)."),
    Task(key="alg-schody-kroki", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: dynamiczne programowanie (schody)",
         prompt=("Ile jest sposobów wejścia po 10 schodkach, jeśli można wchodzić po 1 lub 2 stopnie? "
                 "Format: `Sposoby: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(89, 1e-9, ["sposob", "fibonacc"]),
         expect="Sposoby: 89 (ciąg Fibonacciego: f(10) = 89 dla f(1)=1, f(2)=2)."),
    Task(key="alg-greedy-kontrprzyklad", domain="algorytmy", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: algorytm zachłanny nie jest optymalny",
         prompt=("Wydajemy 6 jednostek monetami {1, 3, 4}. Ile monet da algorytm zachłanny (największe "
                 "najpierw), a ile wynosi rozwiązanie optymalne? Format: `zachłanny: X, optymalny: Y`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _greedy(t),
         expect="zachłanny: 3 (4+1+1), optymalny: 2 (3+3) — zachłanny nie jest optymalny dla tego zbioru."),
    Task(key="alg-dijkstra-wynik", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: Dijkstra — wynik",
         prompt=("Graf: A→B (4), A→C (1), C→B (2), C→D (5), B→D (1), D→E (3). Podaj najkrótsze odległości "
                 "z A do wszystkich wierzchołków. Format: `A: 0, B: X, C: Y, D: Z, E: W`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _dijkstra(t),
         expect="A: 0, B: 3, C: 1, D: 4, E: 7 (A→C→B = 3, A→C→B→D = 4, +D→E = 7)."),

    # ------------------------------------------------------------- kod (realnie)
    Task(key="alg-binary-search-kod", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: wyszukiwanie binarne (kod)",
         prompt=("Napisz `bsearch(xs, target)`, która zwraca indeks elementu w posortowanej liście albo −1. "
                 "Złożoność O(log n). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    xs = list(range(0, 100, 2))
    assert bsearch(xs, 0) == 0
    assert bsearch(xs, 98) == 49
    assert bsearch(xs, 50) == 25
    assert bsearch(xs, 51) == -1
    assert bsearch([], 5) == -1
    assert bsearch([7], 7) == 0
    print('PASS')

_test()
""",
         solution="""
def bsearch(xs, target):
    lo, hi = 0, len(xs) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
"""),
    Task(key="alg-merge-sort-kod", domain="algorytmy", difficulty=3, lang="pl",
         title="Algorytmy: sortowanie przez scalanie (kod, stabilne)",
         prompt=("Zaimplementuj `merge_sort(xs)` (stabilne, zwraca nową listę, nie modyfikuje wejścia). "
                 "Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([]) == []
    assert merge_sort([5, 5, 1]) == [1, 5, 5]
    data = [(1, 'a'), (0, 'b'), (1, 'c'), (0, 'd')]
    assert merge_sort(data) == [(0, 'b'), (0, 'd'), (1, 'a'), (1, 'c')], merge_sort(data)
    original = [4, 2, 9]
    _ = merge_sort(original)
    assert original == [4, 2, 9]
    print('PASS')

_test()
""",
         solution="""
def merge_sort(xs):
    if len(xs) <= 1:
        return list(xs)
    mid = len(xs) // 2
    left = merge_sort(xs[:mid])
    right = merge_sort(xs[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
"""),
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
    print('PASS')

_test()
""",
         solution="""
import heapq


def dijkstra(graph, start):
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float('inf')):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
"""),
    Task(key="alg-onp-kod", domain="algorytmy", difficulty=2, lang="pl",
         title="Algorytmy: kalkulator ONP (kod)",
         prompt=("Napisz `rpn(expr)`, która oblicza wyrażenie w notacji odwrotnej (tokeny oddzielone spacjami, "
                 "operatory + − * /). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert rpn('3 4 + 5 *') == 35
    assert rpn('6 2 / 3 +') == 6
    assert rpn('5') == 5
    assert rpn('2 3 4 * +') == 14
    assert abs(rpn('7 2 /') - 3.5) < 1e-9
    assert rpn('-3 4 +') == 1
    print('PASS')

_test()
""",
         solution="""
def rpn(expr):
    stack = []
    for tok in expr.split():
        if tok in ('+', '-', '*', '/'):
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '-':
                stack.append(a - b)
            elif tok == '*':
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(float(tok) if '.' in tok else int(tok))
    return stack[0]
"""),
]


# ------------------------------------------------------------------ pomocnicze
def _big_o(text: str) -> tuple[float, str]:
    import re

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    hits, notes = 0, []
    patterns = [
        ("bąbelkowe O(n²)", r"(a|bąbelkow|babelkow|bubble)[^.;\n]{0,40}(n\^?2|n²|n\*\*2|kwadrat)"),
        ("scalanie O(n log n)", r"(b|scalan|merge)[^.;\n]{0,40}n\s*log"),
        ("wyszukiwanie O(n)", r"(c|nieposortowan|linear|liniow)[^.;\n]{0,40}(o\s*\(n\)|o\(n\)|liniow)"),
    ]
    for label, pat in patterns:
        ok = bool(re.search(pat, low))
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 3, " | ".join(notes)


def _master(text: str) -> tuple[float, str]:
    low = (text or "").lower().replace(" ", "")
    if "nlogn" in low or "n*log" in low or "nlog" in low:
        return 1.0, "poprawnie O(n log n)"
    if "n^2" in low or "n²" in low or "o(n2)" in low:
        return 0.0, "błędnie: to nie O(n²)"
    if "o(n)" in low or "liniow" in low:
        return 0.3, "niepełnie: sam poziom nie daje O(n)"
    return 0.0, "oczekiwano O(n log n)"


def _rpn(text: str) -> tuple[float, str]:
    import re

    from ..util import numbers

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if not re.search(r"onp|rpn|odwrotn|notacj|wynik|\d\)", body):
        return 0.0, "brak odpowiedzi na pytanie o wyniki ONP"
    nums = numbers(body)
    has_35 = any(abs(v - 35) < 1e-9 for v in nums)
    has_6 = any(abs(v - 6) < 1e-9 for v in nums)
    return (0.5 * has_35 + 0.5 * has_6), f"1)->35 {'ok' if has_35 else 'NIE'} | 2)->6 {'ok' if has_6 else 'NIE'}"


def _knapsack(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if not re.search(r"warto|przedmiot|plecak", body, re.I):
        return 0.0, "brak odpowiedzi o wartości i wybranych przedmiotach"
    val_ok = bool(re.search(r"(warto[śs][ćc]\s*[:=]?\s*9\b|\b9\b)", body)) and not re.search(
        r"warto[śs][ćc]\s*[:=]?\s*(1[0-9]|[2-9]\d)\b", body)
    items_ok = ("(3,4)" in body.replace(" ", "") and "(4,5)" in body.replace(" ", "")) or \
               ("3,4" in body.replace(" ", "") and "4,5" in body.replace(" ", ""))
    score = 0.6 * val_ok + 0.4 * items_ok
    return round(score, 2), f"wartość=9 {'ok' if val_ok else 'NIE'} | przedmioty {'ok' if items_ok else 'NIE'}"


def _greedy(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    greedy = re.search(r"zach[łl]ann\w*\s*[:=]?\s*3\b", body, re.I)
    opt = re.search(r"optymaln\w*\s*[:=]?\s*2\b", body, re.I)
    if greedy and opt:
        return 1.0, "poprawnie: zachłanny 3 monety, optymalnie 2"
    if re.search(r"zach[łl]ann\w*\s*[:=]?\s*2\b", body, re.I):
        return 0.0, "błędnie: zachłanny wydaje 4+1+1, czyli 3 monety"
    return 0.0, "oczekiwano: zachłanny 3, optymalny 2"


def _dijkstra(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    want = {"a": 0, "b": 3, "c": 1, "d": 4, "e": 7}
    hits, notes = 0, []
    for node, value in want.items():
        m = re.search(rf"\b{node}\b\s*[:=]\s*(-?\d+(?:[.,]\d+)?)", body, re.I)
        ok = bool(m) and abs(float(m.group(1).replace(",", ".")) - value) < 1e-9
        hits += ok
        notes.append(f"{node.upper()}={value} {'ok' if ok else 'NIE'}")
    return round(hits / 5, 2), " | ".join(notes)

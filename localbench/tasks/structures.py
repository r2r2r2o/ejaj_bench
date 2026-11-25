"""Struktury danych: stos, kolejka, kopiec, BST, hash, drzewa, implementacje (kod).

Część zadań to implementacje z realnymi testami (piaskownica), część — analiza zachowania struktur.
"""
from __future__ import annotations

import re

from . import Task, register
from ._ext import has_num, kw, nums_all, seq
from ._shard06_numeric import sequence

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="ds-stos-kolejka", domain="struktury_danych", difficulty=1, lang="pl",
         title="Struktury: stos vs kolejka (banalne)",
         prompt=("Czym różni się stos od kolejki? Podaj zasadę (LIFO/FIFO) i po jednym przykładzie "
                 "zastosowania dla każdej struktury."),
         max_tokens=650,
         evaluator=kw([("stos LIFO", ["lifo", "last in", "ostatni na wejściu", "ostatni na wejsciu",
                                      "ostatni wchodzi"]),
                       ("kolejka FIFO", ["fifo", "first in", "pierwszy na wejściu", "pierwszy wchodzi"]),
                       ("przykłady", ["undo", "cofnij", "historia", "nawias", "rekurencj", "call stack",
                                      "drukark", "kolejk", "bufor", "bfs", "wszerz", "dfs"])]),
         expect="Stos jest LIFO (np. undo / rekurencja), kolejka FIFO (np. bufor wydruku / BFS)."),
    Task(key="ds-kopiec-min", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: kopiec binarny (tablica)",
         prompt=("Do pustego kopca minimum wstawiasz kolejno 5, 3, 8, 1. Podaj reprezentację tablicową "
                 "kopca po wszystkich wstawieniach. Format: `Kopiec: [a, b, c, d]`."),
         max_tokens=400,
         evaluator=sequence("heap"),
         expect="Kopiec: [1, 3, 8, 5] — przy naprawie przez podnoszenie (bubble-up)."),
    Task(key="ds-bst-przejscie", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: BST — przejście pre-order",
         prompt=("Budujesz BST wstawiając kolejno 50, 30, 70, 20, 40, 60, 80. Podaj przejście PRE-ORDER. "
                 "Format: `Pre-order: a, b, c, ...`."),
         max_tokens=300,
         evaluator=sequence("bst"),
         expect="Pre-order: 50, 30, 20, 40, 70, 60, 80 (korzeń, lewe poddrzewo, prawe)."),
    Task(key="ds-hash-probing", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: tablica mieszająca i liniowe próbkowanie",
         prompt=("Tablica rozmiaru 7, h(k) = k mod 7, kolizje przez liniowe próbkowanie. Wstawiasz kolejno "
                 "7, 14, 21. Ile ŁĄCZNIE prób (sondowań) wykonają te trzy wstawienia? "
                 "Format: `Próby: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(6, 1e-9, ["prób", "prob", "sondow", "liniow"]),
         expect="Próby: 6 — 7→indeks 0 (1 próba), 14→0 zajęty, 1 (2), 21→0,1 zajęte, 2 (3)."),
    Task(key="ds-zlozonosc-operacji", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: złożoności operacji",
         prompt=("Podaj złożoność: (a) średnią dla wyszukiwania w dobrej tablicy mieszającej, "
                 "(b) wstawianie do kopca w najgorszym przypadku, (c) wyszukiwanie w niezrównoważonym BST w najgorszym przypadku. "
                 "Format: `a: O(...), b: O(...), c: O(...)`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _ds_complexity(t),
         expect="a: O(1), b: O(log n), c: O(n) — hash średnio stały czas, kopiec logarytmiczny, "
                "niezrównoważone BST degeneruje się do listy."),
    Task(key="ds-drzewo-pelne", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: pełne drzewo binarne",
         prompt=("Ile węzłów ma drzewo binarne o czterech poziomach, w którym wszystkie poziomy są całkowicie wypełnione (korzeń na poziomie 1)? "
                 "Format: `Węzły: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(15, 1e-9, ["węzł", "wezl", "poziom"]),
         expect="Węzły: 15 = 2⁴ − 1."),
    Task(key="ds-avl-rotacja", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: rotacja AVL",
         prompt=("Do pustego drzewa AVL wstawiasz 30, 20, 10. Jaką wartość ma korzeń po rebalansowaniu "
                 "i jaka rotacja została wykonana? Format: `Korzeń: X, rotacja: <nazwa>`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _avl(t),
         expect="Korzeń: 20, rotacja: w prawo (LL) — niezbalansowanie po lewej stronie lewego poddrzewa."),
    Task(key="ds-trie", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: drzewo trie",
         prompt=("Do czego służy drzewo trie (prefiksowe) i jaka jest złożoność wyszukania słowa o długości d? "
                 "Format: `Złożoność: O(...)` + jedno zdanie zastosowania."),
         max_tokens=300,
         evaluator=kw([("złożoność", ["o(d)", "o(dług", "o(dlug", "długoś", "dlugos", "liniow"]),
                       ("zastosowanie", ["prefiks", "autouzupełn", "autouzupeln", "słownik", "slownik",
                                         "podpowied", "wyszukiwan", "t9"])]),
         expect="Złożoność O(d) — zależy od długości słowa, nie od liczby słów; używa się jej do "
                "autouzupełniania (prefiksy) i słowników."),
    Task(key="ds-kolejka-cykliczna", domain="struktury_danych", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: kolejka cykliczna",
         prompt=("Kolejka cykliczna w tablicy rozmiaru 5 ma head = 4 i tail = 1 (indeksy, bez licznika). "
                 "head wskazuje następny element do odczytu, tail następne wolne miejsce do zapisu. "
                 "Ile elementów zawiera, jeśli używamy jednego wolnego slotu? Format: `Elementów: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(2, 1e-9, ["element", "slotu", "rozmiar"]),
         expect="Elementów: 2 — (1 − 4) mod 5 = 2."),

    # ------------------------------------------------------------- kod (realnie)
    Task(key="ds-topk-kod", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: k największych elementów (kopiec)",
         prompt=("Napisz `top_k(xs, k)`, która zwraca k największych elementów malejąco (użyj heapq). "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert top_k([5, 1, 9, 3, 7], 2) == [9, 7]
    assert top_k([1, 2], 5) == [2, 1]
    assert top_k([], 3) == []
    assert top_k([4, 4, 2], 2) == [4, 4]
    print('PASS')

_test()
""",
         solution="""
import heapq


def top_k(xs, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, xs)
"""),
    Task(key="ds-nawiasy-kod", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: stos — zbalansowane nawiasy (kod)",
         prompt=("Napisz `balanced(s)`, która sprawdza poprawność nawiasów (), [] i {} w stringu. "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert balanced('()[]{}') is True
    assert balanced('([{}])') is True
    assert balanced('(]') is False
    assert balanced('(((') is False
    assert balanced('') is True
    assert balanced('a(b)c[d]') is True
    assert balanced('([)]') is False, 'nawiasy krzyżują się'
    assert balanced(')([') is False, 'zamknięcie przed otwarciem'
    assert balanced('}{') is False
    assert balanced('([]') is False
    assert balanced('x{a[(b)c]}y') is True
    print('PASS')

_test()
""",
         solution="""
def balanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
"""),
    Task(key="ds-bst-kod", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: BST — wstawianie i in-order (kod)",
         prompt=("Zaimplementuj BST: `insert(root, value)` oraz `inorder(root)` zwracającą posortowaną listę. "
                 "Węzeł to dict `{'v': value, 'l': None, 'r': None}` albo własna klasa. "
                 "Zwróć kod w ```python."),
         max_tokens=1000, kind="code",
         test_code="""
def _test():
    root = None
    for v in (50, 30, 70, 20, 40, 60, 80):
        root = insert(root, v)
    assert inorder(root) == [20, 30, 40, 50, 60, 70, 80], inorder(root)
    root2 = insert(None, 5)
    assert inorder(root2) == [5]

    # Sprawdź faktyczną strukturę drzewa, nie tylko posortowany wynik.
    # Dict wg promptu albo obiekt z typowymi nazwami pól.
    def fields(node):
        if isinstance(node, dict):
            return node['v'], node['l'], node['r']
        for names in (('v', 'l', 'r'), ('value', 'left', 'right'),
                      ('val', 'left', 'right'), ('key', 'left', 'right')):
            try:
                return tuple(getattr(node, name) for name in names)
            except (AttributeError, KeyError):
                continue
        raise AssertionError('węzeł musi udostępniać wartość, lewe i prawe dziecko')
    def check(node, low, high):
        if node is None:
            return []
        value, left, right = fields(node)
        assert (low is None or value > low) and (high is None or value < high)
        return check(left, low, value) + [value] + check(right, value, high)
    assert check(root, None, None) == [20, 30, 40, 50, 60, 70, 80]
    assert check(root2, None, None) == [5]
    print('PASS')

_test()
""",
         solution="""
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    elif value > root['v']:
        root['r'] = insert(root['r'], value)
    return root


def inorder(node):
    if node is None:
        return []
    return inorder(node['l']) + [node['v']] + inorder(node['r'])
"""),
    Task(key="ds-lru-kod", domain="struktury_danych", difficulty=3, lang="pl",
         title="Struktury: cache LRU z wygasaniem (kod)",
         prompt=("Zaimplementuj klasę `TTLCache(capacity, ttl)` — cache LRU, w którym KAŻDY wpis "
                 "ma dodatkowo czas życia. `put(key, value, czas)` zapisuje wpis w chwili `czas`. "
                 "`get(key, czas)` zwraca −1, gdy klucza nie ma ALBO gdy od zapisu minęło więcej "
                 "niż `ttl` (wpis wygasły przestaje zajmować miejsce). Przy przepełnieniu usuń "
                 "najdawniej używany wpis. Zwróć kod w ```python."),
         max_tokens=2100, kind="code",
         test_code="""\
def _test():
    # 1) czyste LRU: 'a' odswiezone, wiec wypada 'b'
    c = TTLCache(2, 100)
    c.put('a', 1, 0); c.put('b', 2, 0)
    assert c.get('a', 10) == 1
    c.put('c', 3, 10)
    assert c.get('b', 20) == -1, 'b powinno wypasc jako najdawniej uzywane'
    # 2) wygasanie po ttl
    c2 = TTLCache(2, 50)
    c2.put('x', 9, 0)
    assert c2.get('x', 40) == 9
    assert c2.get('x', 60) == -1, 'wpis powinien wygasnac po ttl'
    # 3) wygasly wpis nie zajmuje miejsca w pojemnosci
    c3 = TTLCache(1, 10)
    c3.put('old', 1, 0)
    assert c3.get('old', 100) == -1
    c3.put('new', 2, 100)
    assert c3.get('new', 105) == 2
    # 4) nadpisanie klucza odswieza czas zapisu
    c4 = TTLCache(2, 10)
    c4.put('k', 1, 0)
    c4.put('k', 2, 5)
    assert c4.get('k', 12) == 2
    # Równość ttl jest jeszcze ważna; dopiero więcej niż ttl wygasa.
    c5 = TTLCache(2, 10)
    c5.put('edge', 7, 0)
    assert c5.get('edge', 9) == 7
    assert c5.get('edge', 10) == 7
    assert c5.get('edge', 11) == -1
    # A jest najnowsze wg LRU, ale wygasło; B jest starsze wg LRU, lecz żywe.
    c6 = TTLCache(2, 10)
    c6.put('A', 1, 0); c6.put('B', 2, 5)
    assert c6.get('A', 9) == 1
    c6.put('C', 3, 11)
    assert c6.get('B', 11) == 2, 'wygasłe A nie może wyprzeć żywego B'
    assert c6.get('A', 11) == -1
    assert c6.get('C', 11) == 3
    print('PASS')

_test()
""",
         solution="""\
from collections import OrderedDict


class TTLCache:
    def __init__(self, capacity, ttl):
        self.capacity = capacity
        self.ttl = ttl
        self.data = OrderedDict()      # klucz -> (wartosc, czas_zapisu)

    def _wygasly(self, czas_zapisu, teraz):
        return teraz - czas_zapisu > self.ttl

    def _usun_wygasle(self, teraz):
        # wpisy wygasle nie moga zajmowac miejsca w pojemnosci
        martwe = [k for k, (v, t) in self.data.items() if self._wygasly(t, teraz)]
        for k in martwe:
            del self.data[k]

    def get(self, key, czas):
        if key not in self.data:
            return -1
        wartosc, zapis = self.data[key]
        if self._wygasly(zapis, czas):
            del self.data[key]
            return -1
        self.data.move_to_end(key)     # uzycie odswieza pozycje LRU
        return wartosc

    def put(self, key, value, czas):
        self._usun_wygasle(czas)
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = (value, czas)  # nadpisanie odswieza czas zapisu
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
"""),
]


# ------------------------------------------------------------------ pomocnicze
def _ints(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", text or "")]


def _heap_array(text: str) -> tuple[float, str]:
    """Kopiec [1, 3, 8, 5] — kolejność w tablicy ma znaczenie, ale musimy mieć 4 liczby."""
    body = text or ""
    # sekwencja w nawiasach ma priorytet
    m = re.search(r"[\[(]([\d,\s]+)[\])]", body)
    values = [int(x) for x in re.findall(r"\d+", m.group(1))] if m else _ints(body)
    if [1, 3, 8, 5] in [values[i:i + 4] for i in range(max(1, len(values) - 3))] and values[:4] == [1, 3, 8, 5]:
        return 1.0, "poprawnie [1, 3, 8, 5]"
    if sorted(values[:4]) == [1, 3, 5, 8] and values[:4] != [1, 3, 8, 5]:
        return 0.0, f"zły układ tablicy: {values[:4]} — kopiec musi mieć 1 w korzeniu i 3 pod nim"
    if values[:4] == [1, 3, 8, 5]:
        return 1.0, "poprawnie [1, 3, 8, 5]"
    return 0.0, f"oczekiwano [1, 3, 8, 5], jest {values[:4]}"


def _ds_complexity(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    checks = [
        ("hash O(1)", r"(a)[^\n;]{0,40}(o\(1\)|stał|stal|constant)"),
        ("kopiec O(log n)", r"(b)[^\n;]{0,40}(log)"),
        ("BST O(n)", r"(c)[^\n;]{0,40}o\(n\)"),
    ]
    hits, notes = 0, []
    for label, pat in checks:
        ok = bool(re.search(pat, low))
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 3, " | ".join(notes)


def _avl(text: str) -> tuple[float, str]:
    low = (text or "").lower()
    root_ok = bool(re.search(r"korze[ńn]\w*\s*[:=]?\s*20\b", low)) or bool(re.search(r"\b20\b", low))
    rot_ok = ("prawo" in low or "right" in low or "ll" in low or "w prawo" in low) and \
             not re.search(r"lew\w*\s+rotacj", low)
    score = 0.5 * root_ok + 0.5 * rot_ok
    return round(score, 2), f"korzeń=20 {'ok' if root_ok else 'NIE'} | rotacja w prawo {'ok' if rot_ok else 'NIE'}"


def _preorder(text: str) -> tuple[float, str]:
    """Pre-order BST: dokładnie 50, 30, 20, 40, 70, 60, 80 (kolejność ma znaczenie)."""
    from ..util import numbers

    body = text or ""
    if len(body.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    pos = body.lower().find("pre")
    segment = body[pos:pos + 120] if pos >= 0 else body
    values = [int(v) for v in numbers(segment) if float(v).is_integer()]
    want = [50, 30, 20, 40, 70, 60, 80]
    if values[:7] == want:
        return 1.0, "poprawnie: 50, 30, 20, 40, 70, 60, 80"
    if sorted(values[:7]) == sorted(want):
        return 0.0, f"zła kolejność przejścia: {values[:7]} (to nie pre-order)"
    return 0.0, f"oczekiwano {want}, jest {values[:7]}"

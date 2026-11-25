"""Zadania programistyczne (Python): implementacja, debugowanie, jakość kodu."""
from __future__ import annotations

import re

from . import Task, register

_T: list[Task] = []


def fill() -> None:
    register(_T)


PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

# ------------------------------------------------------------- IMPLEMENTACJA
_T += [
    Task(
        key="kod-fizzbuzz", domain="kod", difficulty=1, lang="pl",
        title="FizzBuzz z wieloma dzielnikami",
        prompt=(
            "Napisz funkcję `fizzbuzz(n)` zwracającą listę stringów dla 1..n: 'Fizz' (÷3), 'Buzz' (÷5), "
            "'FizzBuzz' (÷15), w innym wypadku liczba jako string.\n" + PY_ONLY
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert fizzbuzz(15) == ['1','2','Fizz','4','Buzz','Fizz','7','8','Fizz','Buzz','11','Fizz','13','14','FizzBuzz'], fizzbuzz(15)
    assert fizzbuzz(0) == [] and fizzbuzz(1) == ['1']
    print('PASS')

_test()
""",
        solution="""
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append('FizzBuzz')
        elif i % 3 == 0:
            out.append('Fizz')
        elif i % 5 == 0:
            out.append('Buzz')
        else:
            out.append(str(i))
    return out
""",
        expect="lista 1..15",
    ),
    Task(
        key="kod-statystyki", domain="kod", difficulty=1, lang="pl",
        python_forbid_names=["statistics"],
        title="Statystyki z przypadkami brzegowymi",
        prompt=(
            "Napisz `stats(nums)` zwracające `{'min','max','mean'}` — mean zaokrąglona do 2 miejsc, "
            "dla pustej listy `None`. Bez modułu `statistics`.\n" + PY_ONLY
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert stats([]) is None
    assert stats([4]) == {'min': 4, 'max': 4, 'mean': 4.0}
    r = stats([5, 1, 4, 2, 3]); assert r['min'] == 1 and r['max'] == 5 and abs(r['mean'] - 3.0) < 1e-9
    assert abs(stats([1, 2, 2])['mean'] - 1.67) < 1e-9
    print('PASS')

_test()
""",
        solution="""
def stats(nums):
    if not nums:
        return None
    return {'min': min(nums), 'max': max(nums), 'mean': round(sum(nums) / len(nums), 2)}
""",
        expect="min/max/mean + None",
    ),
    Task(
        key="kod-liczby-rzymskie", domain="kod", difficulty=2, lang="pl",
        title="Liczby rzymskie w obie strony",
        prompt=(
            "Napisz `to_roman(n)` (1..3999 -> string) i `from_roman(s)` (z powrotem).\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    cases = {1:'I',4:'IV',9:'IX',40:'XL',90:'XC',400:'CD',900:'CM',1994:'MCMXCIV',2024:'MMXXIV',3999:'MMMCMXCIX'}
    for n, r in cases.items():
        assert to_roman(n) == r, (n, to_roman(n))
        assert from_roman(r) == n, (r, from_roman(r))
    for n in range(1, 400, 7):
        assert from_roman(to_roman(n)) == n
    print('PASS')

_test()
""",
        solution="""
VALUES = [('M',1000),('CM',900),('D',500),('CD',400),('C',100),('XC',90),('L',50),('XL',40),('X',10),('IX',9),('V',5),('IV',4),('I',1)]

def to_roman(n):
    out = ''
    for sym, val in VALUES:
        while n >= val:
            out += sym
            n -= val
    return out

def from_roman(s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total = 0
    for i, ch in enumerate(s):
        v = vals[ch]
        total += -v if i + 1 < len(s) and vals[s[i + 1]] > v else v
    return total
""",
        expect="MCMXCIV = 1994",
    ),
    Task(
        key="kod-anagramy", domain="kod", difficulty=2, lang="pl",
        title="Grupowanie anagramów",
        prompt=(
            "Napisz `group_anagrams(words)` zwracające listę grup anagramów (każda grupa posortowana "
            "alfabetycznie, grupy posortowane po pierwszym elemencie).\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    r = group_anagrams(['eat','tea','tan','ate','nat','bat'])
    assert r == [['ate','eat','tea'], ['bat'], ['nat','tan']], r
    assert group_anagrams([]) == []
    assert group_anagrams(['a','a']) == [['a','a']]
    print('PASS')

_test()
""",
        solution="""
def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault(''.join(sorted(w)), []).append(w)
    return sorted([sorted(g) for g in groups.values()], key=lambda g: g[0])
""",
        expect="3 grupy",
    ),
    Task(
        key="kod-bisekcja", domain="kod", difficulty=2, lang="pl",
        title="Wyszukiwanie binarne z invariantami",
        prompt=(
            "Napisz `bsearch(arr, x)` zwracające indeks elementu lub -1. Tablica posortowana rosnąco.\n" + PY_ONLY
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    a = [1, 3, 5, 7, 9, 11]
    assert bsearch(a, 7) == 3 and bsearch(a, 1) == 0 and bsearch(a, 11) == 5
    assert bsearch(a, 4) == -1 and bsearch([], 1) == -1 and bsearch([2], 2) == 0
    print('PASS')

_test()
""",
        solution="""
def bsearch(arr, x):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == x:
            return mid
        if arr[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""",
        expect="indeks lub -1",
    ),
    Task(
        key="kod-json-flatten", domain="kod", difficulty=2, lang="pl",
        title="Spłaszczanie zagnieżdżonego JSON",
        prompt=(
            "Napisz `flatten(obj)` zamieniające zagnieżdżony dict w płaski z kluczami łączonymi kropką "
            "(`{'a': {'b': 1}}` -> `{'a.b': 1}`). Listy traktuj jako wartość liściową.\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert flatten({'a': {'b': 1}}) == {'a.b': 1}
    assert flatten({'a': 1, 'b': {'c': {'d': 2}}}) == {'a': 1, 'b.c.d': 2}
    assert flatten({}) == {}
    assert flatten({'x': [1, 2]}) == {'x': [1, 2]}
    print('PASS')

_test()
""",
        solution="""
def flatten(obj, prefix=''):
    out = {}
    for k, v in obj.items():
        key = f'{prefix}.{k}' if prefix else k
        if isinstance(v, dict):
            out.update(flatten(v, key))
        else:
            out[key] = v
    return out
""",
        expect="a.b = 1",
    ),
    Task(
        key="kod-lru", domain="kod", difficulty=3, lang="pl",
        title="Cache LRU",
        prompt=(
            "Napisz klasę `LRUCache(capacity)` z metodami `get(key)` (zwraca -1 gdy brak) i `put(key, value)`. "
            "Po przekroczeniu pojemności usuń najdawniej używany element.\n" + PY_ONLY
        ),
        # 2100 nie starczylo: w przebiegu 20261111-214702 model zuzywal 1200
        # tokenow i urwal kod w polowie `put()` (implementacja liste na wezlach).
        # Prompt zabrania wyjasnien, wiec caly budzet idzie na kod — 2400 to sufit.
        max_tokens=2400, kind="code",
        test_code="""
def _test():
    c = LRUCache(2)
    c.put(1, 1); c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)                 # usunie 2
    assert c.get(2) == -1
    assert c.get(3) == 3
    c.put(4, 4)                 # usunie 1
    assert c.get(1) == -1
    c2 = LRUCache(1); c2.put(1, 1); assert c2.get(1) == 1
    print('PASS')

_test()
""",
        solution="""
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
""",
        expect="LRU semantics",
    ),
    Task(
        key="kod-kafelki", domain="kod", difficulty=3, lang="pl",
        title="Programowanie dynamiczne: minimalne koszty",
        prompt=(
            "Masz listę kosztów `costs`, gdzie `costs[i]` to koszt wejścia na stopień i. Możesz wejść "
            "na stopień 0 lub 1, potem na i+1 lub i+2. Koszt dotarcia na szczyt = suma kosztów odwiedzonych stopni. "
            "Napisz `min_cost(costs)` zwracające minimalny koszt dotarcia na szczyt.\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    assert min_cost([10, 15, 20]) == 15, min_cost([10, 15, 20])
    assert min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6, min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
    assert min_cost([0, 0]) == 0
    assert min_cost([5]) == 5
    print('PASS')

_test()
""",
        solution="""
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    a, b = costs[0], costs[1]
    for i in range(2, n):
        a, b = b, costs[i] + min(a, b)
    return min(a, b)
""",
        expect="15 i 6",
    ),
    Task(
        key="kod-parser-csv", domain="kod", difficulty=2, lang="pl",
        title="Parser CSV z cudzysłowami",
        prompt=(
            "Napisz `parse_csv(line)` dzielące linię CSV na pola. Obsłuż pola w cudzysłowach zawierające "
            "przecinki i podwójne cudzysłowy (`\"\"` to jeden znak `\"`).\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    assert parse_csv('a,b,c') == ['a', 'b', 'c']
    assert parse_csv('"a,b",c') == ['a,b', 'c']
    q = chr(34)
    assert parse_csv(q + 'ma ' + q + q + 'cytat' + q + q + q + ',x') == ['ma ' + q + 'cytat' + q, 'x']
    assert parse_csv('') == ['']
    assert parse_csv('a,,c') == ['a', '', 'c']
    print('PASS')

_test()
""",
        solution="""
def parse_csv(line):
    out, field, in_q, i = [], '', False, 0
    while i < len(line):
        ch = line[i]
        if in_q:
            if ch == '"':
                if i + 1 < len(line) and line[i + 1] == '"':
                    field += '"'; i += 1
                else:
                    in_q = False
            else:
                field += ch
        elif ch == '"':
            in_q = True
        elif ch == ',':
            out.append(field); field = ''
        else:
            field += ch
        i += 1
    out.append(field)
    return out
""",
        expect="obsługa cudzysłowów",
    ),
    Task(
        key="kod-zakresy", domain="kod", difficulty=3, lang="pl",
        title="Scalanie przedziałów",
        prompt=(
            "Napisz `merge_ranges(ranges)` scalające nachodzące i stykające się przedziały domknięte "
            "podane jako listy `[start, end]`. Wynik posortowany.\n" + PY_ONLY
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert merge_ranges([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge_ranges([[1,4],[4,5]]) == [[1,5]]
    assert merge_ranges([]) == []
    assert merge_ranges([[5,6],[1,2]]) == [[1,2],[5,6]]
    assert merge_ranges([[1,10],[2,3]]) == [[1,10]]
    print('PASS')

_test()
""",
        solution="""
def merge_ranges(ranges):
    if not ranges:
        return []
    ranges = sorted(ranges)
    out = [list(ranges[0])]
    for start, end in ranges[1:]:
        if start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
""",
        expect="3 przedziały",
    ),
]

# ----------------------------------------------------- WYSOKIEJ JAKOSCI (review)
_T += [
    Task(
        key="kod-jakosc-bezpieczenstwo", domain="kod", difficulty=3, lang="pl",
        title="Kod bez podatności (SQL injection)",
        prompt=(
            "Napisz funkcję `get_user(conn, username)` (obsługa sqlite3) zwracającą wiersz użytkownika. "
            "Wymagania: użyj zapytań parametryzowanych (BEZ f-stringów w SQL), dodaj `LIMIT 1`. "
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
import sqlite3
def _test():
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, admin INTEGER)')
    conn.execute("INSERT INTO users (name, admin) VALUES ('ala', 0), ('bob', 1)")
    _rpc_sql_trace_start(conn)
    row = get_user(conn, 'bob')
    assert row is not None and ('bob' in row), row
    statements = _rpc_sql_trace_read(conn)
    user_queries = [sql for sql in statements if _sql_reads_users(sql)]
    assert user_queries and all(_sql_top_level_limit_one(sql) for sql in user_queries), statements
    assert get_user(conn, "x' OR '1'='1") is None
    print('PASS')

_test()
""",
        solution="""
def get_user(conn, username):
    cur = conn.execute('SELECT id, name, admin FROM users WHERE name = ? LIMIT 1', (username,))
    return cur.fetchone()
""",
        expect="parametryzacja + LIMIT 1",
    ),
    Task(
        key="kod-zlozonosc", domain="kod", difficulty=3, lang="pl",
        title="Wydajny algorytm (złożoność)",
        prompt=(
            "Napisz `pair_sum(nums, target)` zwracające True, jeśli w liście istnieje para różnych indeksów "
            "o sumie równej target. Wymaganie: złożoność O(n). Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert pair_sum([1, 2, 3], 5) is True
    assert pair_sum([1, 2, 3], 7) is False
    assert pair_sum([2, 2], 4) is True
    assert pair_sum([], 0) is False
    assert pair_sum([1], 2) is False
    # Zdalny obiekt pozwala mierzyć odczyty tam, gdzie działa kod kandydata.
    values = _rpc_tracked_list(list(range(120)))
    assert pair_sum(values, -1) is False
    assert values.reads <= 8 * 120
    # Licz także dodawania/odejmowania elementów po zwykłej kopii listy.
    assert values.ops <= 8 * 120
    print('PASS')

_test()
""",
        solution="""
def pair_sum(nums, target):
    seen = set()
    for n in nums:
        if target - n in seen:
            return True
        seen.add(n)
    return False
""",
        expect="O(n) z set()",
    ),
    Task(
        key="kod-test-jednostkowy", domain="kod", difficulty=3, lang="pl",
        title="Napisanie testów jednostkowych",
        prompt=(
            "Masz funkcję `discount(price, is_member)` zwracającą cenę po rabacie: 10% dla każdego, "
            "dodatkowe 5% (łącznie) dla członka; cena nie może być ujemna, a dla `price <= 0` ma być ValueError. "
            "Napisz testy pytest (co najmniej 4), które wykryją typowe błędy implementacji. "
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=900, kind="code",
        test_code="""
import pytest

def _reference(price, is_member):
    if price <= 0:
        raise ValueError('price must be positive')
    rate = 0.15 if is_member else 0.10
    return price * (1 - rate)

def _run_tests_on(impl, tests_src):
    ns = {'pytest': pytest, 'discount': impl, 'approx': pytest.approx, '__file__': globals().get('__file__', '')}
    exec(tests_src, ns)
    names = [n for n in ns if n.startswith('test_')]
    assert names, 'brak funkcji test_*'
    for n in names:
        ns[n]()
    return len(names)

def _test():
    src = open(__file__).read()
    # plik = [testy modelu] + [ten harness]; marker skladamy w runtime, zeby nie trafic na
    # wlasne zrodlo harnessu przy podziale pliku
    # testy modelu to wszystko PRZED definicja harnessu; dzielimy po sygnaturze funkcji,
    # ktorej model nie ma powodu pisac (a jesli napisze - jego problem)
    tests_src = chr(10).join(
        ln for ln in src.split("def _run_tests_on(")[0].splitlines() if ln.strip() not in ("pass", "")
    )
    n = _run_tests_on(_reference, tests_src)
    # testy musza wywrocic sie na zepsutej implementacji:
    def broken_1(price, is_member):
        return price  # brak rabatu
    def broken_2(price, is_member):
        if price <= 0:
            raise ValueError()
        return price * 0.9  # błąd: członek dostaje tylko 10% rabatu
    caught = 0
    for broken in (broken_1, broken_2):
        try:
            _run_tests_on(broken, tests_src)
        except AssertionError:
            caught += 1
        except Exception:
            caught += 1
    assert caught >= 1, 'testy nie wykrywają zepsutej implementacji'
    assert n >= 4, f'oczekiwano >=4 testów, jest {n}'
    print('PASS')

_test()
""",
        solution="""
import pytest

def test_zwykla_cena():
    assert discount(100, False) == pytest.approx(90.0)

def test_czlonek():
    assert discount(100, True) == pytest.approx(85.0)

def test_ujemna_cena():
    with pytest.raises(ValueError):
        discount(-5, False)

def test_zero():
    with pytest.raises(ValueError):
        discount(0, True)

def test_zaokraglenie():
    assert discount(19.99, False) == pytest.approx(17.991, rel=1e-6)
""",
        expect="≥4 testy wykrywające błędy",
    ),
]


# ------------------------------------------------------------------ pomocnik
def _keywords_re(*patterns: str):
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        missing = [p for p in patterns if not re.search(p, body, re.I | re.S)]
        score = (len(patterns) - len(missing)) / len(patterns)
        return score, ("ok" if not missing else "brak: " + ", ".join(missing))

    return _ev

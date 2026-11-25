"""Wektory, macierze i algebra liniowa: działania, wyznaczniki, układy, rząd, wartości własne.

Ocena: `seq()` (struktura macierzy/wektora) oraz `nums_all()`/`has_num()` dla wielkości skalarnych.
Każda wartość wzorcowa policzona niezależnie (numpy / ręcznie).
"""
from __future__ import annotations

import re

from . import Task, register
from ._ext import has_num, kw, nums_all, seq

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    # ------------------------------------------------------------- wektory
    Task(key="vec-dodawanie-iloczyn", domain="wektory", difficulty=1, lang="pl",
         title="Wektory: suma i iloczyn skalarny",
         prompt=("Dane są wektory a = [1, 2, 3] i b = [4, −1, 2]. Podaj a + b oraz a·b. "
                 "Format: `suma: [x, y, z], a·b: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sum_dot(t),
         expect="suma: [5, 1, 5], a·b: 8 (4 − 2 + 6)."),
    Task(key="vec-dlugosc-normalizacja", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: długość i wektor jednostkowy",
         prompt=("Dla wektora v = [3, 4] podaj jego długość i znormalizowany wektor jednostkowy. "
                 "Format: `|v| = <liczba>, v̂ = [x, y]`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _norm_vec(t),
         expect="|v| = 5, v̂ = [0,6, 0,8]."),
    Task(key="vec-iloczyn-wektorowy", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: iloczyn wektorowy",
         prompt="Oblicz a × b dla a = [1, 2, 3] i b = [4, 5, 6]. Format: `a × b = [x, y, z]`.",
         max_tokens=300,
         evaluator=seq([[-3, 6, -3]]),
         expect="a × b = [−3, 6, −3]."),
    Task(key="vec-kat-miedzy", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: kąt między wektorami",
         prompt=("Jaki kąt tworzą wektory a = [1, 0, 0] i b = [1, 1, 0]? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=400,
         evaluator=has_num(45, 1e-6, ["kąt", "kat", "45"]),
         expect="Kąt: 45° (cos = 1/√2)."),
    Task(key="vec-rzut", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: rzut prostopadły",
         prompt=("Oblicz rzut wektora b = [3, 1, 1] na kierunek a = [1, 2, 2]. "
                 "Format: `proj_a(b) = [x, y, z]`."),
         max_tokens=500,
         evaluator=seq([[7 / 9, 14 / 9, 14 / 9]], tol=2e-3),
         expect="proj = (7/9)·[1,2,2] = [0,7778, 1,5556, 1,5556]."),
    Task(key="vec-prostopadlosc", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: dobór parametru (prostopadłość)",
         prompt=("Dla jakiego k wektory u = [2, k, 3] i v = [1, 2, −1] są prostopadłe? "
                 "Format: `k = <liczba>`."),
         max_tokens=300,
         evaluator=has_num(0.5, 1e-9, ["k", "0,5", "1/2"]),
         expect="k = 0,5 (u·v = 2 + 2k − 3 = 0)."),
    Task(key="vec-iloczyn-mieszany", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: iloczyn mieszany i objętość",
         prompt=("Oblicz iloczyn mieszany (a × b)·c dla a = [1, 2, 3], b = [4, 5, 6], c = [7, 8, 10]. "
                 "Format: `Wynik: <liczba>`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _mixed(t),
         expect="Wynik: −3 (wartość bezwzględna to objętość równoległościanu)."),
    Task(key="vec-pole-trojkata", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: pole trójkąta z wektorów",
         prompt=("Pole trójkąta o wierzchołkach A = (0,0,0), B = (4,1,0), C = (2,3,0) to połowa długości "
                 "iloczynu wektorowego AB × AC. Podaj pole. Format: `Pole: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(5, 1e-6, ["pole", "trójkąt", "trojkat"]),
         expect="Pole: 5 (|AB × AC| = |[0, 0, 10]| = 10; 10/2)."),
    Task(key="vec-kat-cos", domain="wektory", difficulty=3, lang="pl",
         title="Wektory: cosinus kąta",
         prompt=("Oblicz cosinus kąta między u = [2, −1, 2] i w = [1, 2, 2]. Podaj dokładną wartość "
                 "(ułamek) i przybliżenie. Format: `cos = <ułamek>`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _cos(t),
         expect="cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3)."),
    Task(key="vec-wymiar-przestrzeni", domain="wektory", difficulty=2, lang="pl",
         title="Wektory: liniowa niezależność",
         prompt=("Czy wektory [1, 2, 3], [0, 1, 4] i [5, 6, 0] są liniowo niezależne? Podaj wyznacznik "
                 "macierzy z tych wektorów i odpowiedź tak/nie. Format: `det = X, niezależne: tak/nie`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _indep(t),
         expect="det = 1 (≠ 0), więc tak — wektory są liniowo niezależne."),

    # ------------------------------------------------------------- macierze
    Task(key="mat-mnozenie", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: mnożenie 2×2",
         prompt=("Pomnóż macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]] (A·B). "
                 "Format: `A·B = [[a, b], [c, d]]`."),
         max_tokens=350,
         evaluator=seq([[19, 22], [43, 50]]),
         expect="A·B = [[19, 22], [43, 50]]."),
    Task(key="mat-mnozenie-nieprzemienne", domain="macierze", difficulty=3, lang="pl", tags=["edge"],
         title="Macierze: mnożenie nie jest przemienne",
         prompt=("A = [[1, 2], [3, 4]], B = [[0, 1], [1, 0]]. Podaj A·B oraz B·A. "
                 "Format: `A·B = [[..],[..]], B·A = [[..],[..]]`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _both_products(t),
         expect="A·B = [[2, 1], [4, 3]], B·A = [[3, 4], [1, 2]] — iloczyn macierzy nie jest przemienny."),
    Task(key="mat-mnozenie-2x3", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: wymiary 2×3 · 3×2",
         prompt=("Pomnóż A = [[1, 2, 3], [4, 5, 6]] przez B = [[7, 8], [9, 10], [11, 12]]. "
                 "Format: `A·B = [[x, y], [z, w]]`."),
         max_tokens=550,
         evaluator=seq([[58, 64], [139, 154]]),
         expect="A·B = [[58, 64], [139, 154]]."),
    Task(key="mat-wyznacznik-2x2", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: wyznacznik 2×2",
         prompt="Podaj wyznacznik macierzy [[3, 8], [4, 6]]. Format: `det = <liczba>`.",
         max_tokens=250,
         evaluator=has_num(-14, 1e-9, ["det", "wyznacznik"]),
         expect="det = 3·6 − 8·4 = −14."),
    Task(key="mat-wyznacznik-3x3", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wyznacznik 3×3",
         prompt="Oblicz wyznacznik macierzy [[1, 2, 3], [4, 5, 6], [7, 8, 10]]. Format: `det = <liczba>`.",
         max_tokens=500,
         evaluator=has_num(-3, 1e-9, ["det", "wyznacznik"]),
         expect="det = −3. Rozwinięcie Laplace'a: 1·(50−48) − 2·(40−42) + 3·(32−35) = 2 + 4 − 9."),
    Task(key="mat-transpozycja", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: transpozycja",
         prompt="Podaj transpozycję macierzy [[1, 2, 3], [4, 5, 6]]. Format: `Aᵀ = [[..],[..],[..]]`.",
         max_tokens=300,
         evaluator=seq([[1, 4], [2, 5], [3, 6]]),
         expect="Aᵀ = [[1, 4], [2, 5], [3, 6]] (wiersze stają się kolumnami)."),
    Task(key="mat-macierz-odwrotna", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: macierz odwrotna 2×2",
         prompt=("Oblicz macierz odwrotną do [[4, 7], [2, 6]]. Format: `A⁻¹ = [[a, b], [c, d]]`."),
         max_tokens=500,
         evaluator=seq([[0.6, -0.7], [-0.2, 0.4]], tol=2e-3),
         expect="A⁻¹ = [[0,6, −0,7], [−0,2, 0,4]] — to 1/10 · [[6, −7], [−2, 4]]."),
    Task(key="mat-uklad-macierzowy", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: układ równań",
         prompt=("Rozwiąż układ: 2x + y = 7, x − y = 2 (metodą macierzową lub przez podstawienie). "
                 "Format: `x = X, y = Y`."),
         max_tokens=900,
         evaluator=lambda t, _=(""): _linear_system(t),
         expect="x = 3, y = 1."),
    Task(key="mat-rzad", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: rząd macierzy",
         prompt=("Podaj rząd macierzy [[1, 2, 3], [2, 4, 6], [1, 1, 1]]. Format: `rząd = <liczba>`."),
         max_tokens=300,
         evaluator=has_num(2, 1e-9, ["rząd", "rzad", "rank"]),
         expect="rząd = 2 (drugi wiersz jest 2× pierwszy; pierwszy i trzeci są niezależne)."),
    Task(key="mat-sl-rzad-kolumn", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: ślad macierzy",
         prompt="Podaj ślad (trace) macierzy [[1, 2], [3, 4]]. Format: `trace = <liczba>`.",
         max_tokens=250,
         evaluator=has_num(5, 1e-9, ["trace", "ślad", "slad"]),
         expect="trace = 1 + 4 = 5."),
    Task(key="mat-wartosci-wlasne", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wartości własne 2×2",
         prompt=("Podaj wartości własne macierzy [[2, 1], [1, 2]]. Format: `λ₁ = X, λ₂ = Y`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _eigen(t),
         expect="λ = 3 i λ = 1 (det(A − λI) = (2−λ)² − 1)."),
    Task(key="mat-obrot", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: macierz obrotu",
         prompt=("Zastosuj macierz obrotu o 90° (przeciwnie do ruchu wskazówek zegara): [[0, −1], [1, 0]] "
                 "do wektora [1, 0]. Format: `Wynik: [x, y]`."),
         max_tokens=300,
         evaluator=seq([[0, 1]]),
         expect="Wynik: [0, 1] — wektor (1,0) obraca się w (0,1)."),
    Task(key="mat-macierz-jednostkowa", domain="macierze", difficulty=1, lang="pl",
         title="Macierze: macierz jednostkowa (banalne)",
         prompt=("Czym jest macierz jednostkowa I₃ i ile wynosi A·I₃ dla dowolnej macierzy A o wymiarze 3×3? "
                 "Format: `A·I₃ = <odpowiedź>`."),
         max_tokens=400,
         evaluator=kw([("jednostkowa", ["jedynk", "diagonal", "przekątn", "przekatn"]),
                       ("wynik", ["ta sama macierz", "nie zmienia", "bez zmian", "równa się a", "rowna sie a",
                                  "= a", "równa a", "rowna a", "a·i", "a*i", "a razy i"])]),
         expect="I₃ ma jedynki na przekątnej i zera poza nią; A·I₃ = A (macierz nie zmienia się)."),

    # ------------------------------------------------------ kod (realnie)
    Task(key="mat-det-kod", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wyznacznik rekurencyjnie (kod)",
         prompt=("Napisz `det(m)`, która liczy wyznacznik macierzy kwadratowej dowolnego rozmiaru "
                 "(rekurencyjnie, bez numpy). Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    assert det([[5]]) == 5
    assert det([[1, 2], [3, 4]]) == -2
    assert det([[3, 8], [4, 6]]) == -14
    assert det([[1, 2, 3], [4, 5, 6], [7, 8, 10]]) == -3
    assert det([[2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 4, 0], [0, 0, 0, 5]]) == 120
    print('PASS')

_test()
""",
         solution="""
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    total = 0
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in m[1:]]
        total += ((-1) ** j) * m[0][j] * det(minor)
    return total
"""),
    Task(key="mat-mnozenie-kod", domain="macierze", difficulty=2, lang="pl",
         title="Macierze: mnożenie macierzy (kod)",
         prompt=("Napisz `matmul(a, b)`, która mnoży dwie macierze (listy list) i zwraca listę list "
                 "(bez numpy). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    assert matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]) == [[58, 64], [139, 154]]
    assert matmul([[1]], [[2]]) == [[2]]
    print('PASS')

_test()
""",
         solution="""
def matmul(a, b):
    n, k, m = len(a), len(b), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(m)] for i in range(n)]
"""),
    Task(key="vec-kod-skalarny", domain="wektory", difficulty=1, lang="pl",
         title="Wektory: iloczyn skalarny (kod, banalne)",
         prompt=("Napisz `dot(a, b)`, która zwraca iloczyn skalarny dwóch wektorów (list liczb) i rzuca "
                 "`ValueError`, gdy długości się różnią. Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    assert dot([], []) == 0
    try:
        dot([1, 2], [1])
    except ValueError:
        pass
    else:
        raise AssertionError('brak ValueError')
    for a, b in [([1], [1, 2]), ([], [1]), ([1], [])]:
        try:
            dot(a, b)
        except ValueError:
            pass
        else:
            raise AssertionError('brak ValueError dla nierównych długości')
    print('PASS')

_test()
""",
         solution="""
def dot(a, b):
    if len(a) != len(b):
        raise ValueError('różne długości')
    return sum(x * y for x, y in zip(a, b))
"""),
]


# ------------------------------------------------------------------ pomocnicze
def _has_numbers(text: str, values: list[float]) -> bool:
    from ..util import numbers

    found = numbers(text or "")
    return all(any(abs(f - v) <= 2e-3 * max(1.0, abs(v)) for f in found) for v in values)


def _ids(text: str) -> set[int]:
    import re

    return {int(x) for x in re.findall(r"-?\d+", text or "")}


def _sum_dot(text: str) -> tuple[float, str]:
    """suma [5,1,5] oraz a·b = 8 (suma musi mieć poprawną strukturę wektorową)."""
    import re

    from ._ext import seq as _seq

    low = (text or "").lower()
    if not re.search(r"suma|\+|dodaw", low) or not re.search(r"skalarn|·|dot|iloczyn", low):
        return 0.0, "brak opisu: potrzebna suma wektorów ORAZ iloczyn skalarny"
    s_sum, d_sum = _seq([[5, 1, 5]])(text)
    ok_dot = _has_numbers(text.split("·b")[-1] if "·b" in text else text, [8])
    if not ok_dot:
        # akceptuj jawne "iloczyn skalarny: 8"
        low = (text or "").lower()
        pos = low.find("skalarn")
        ok_dot = pos >= 0 and _has_numbers(text[pos:pos + 40], [8])
    score = 0.5 * s_sum + 0.5 * ok_dot
    return round(score, 2), f"suma={s_sum:.2f} | a·b={'ok' if ok_dot else 'NIE'}"


def _norm_vec(text: str) -> tuple[float, str]:
    import re

    from ._ext import seq as _seq

    if not re.search(r"długo|dlugo|norma|\|v\||\|\s*v\s*\|", text or "", re.I):
        return 0.0, "brak długości wektora w odpowiedzi"
    ok_len = _has_numbers(text, [5])
    s_vec, _ = _seq([[0.6, 0.8]], tol=2e-3)(text)
    return round(0.5 * ok_len + 0.5 * s_vec, 2), f"|v|={'ok' if ok_len else 'NIE'} | v̂={s_vec:.2f}"


def _mixed(text: str) -> tuple[float, str]:
    body = (text or '').replace('−', '-')
    matches = list(re.finditer(r'(?i)\bwynik\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)', body))
    if matches:
        values = [float(m.group(1).replace(',', '.')) for m in matches]
        return (1.0 if values == [-3.0] else 0.0), f'oznaczony wynik: {values}'
    if re.fullmatch(r'\s*-3(?:[.,]0+)?\s*[.!]?\s*', body):
        return 1.0, 'poprawnie −3'
    return 0.0, 'oczekiwano oznaczonego wyniku −3'


def _cos(text: str) -> tuple[float, str]:
    from fractions import Fraction
    body = (text or '').replace('−', '-')
    m = re.search(r'(?i)\bcos(?:inus)?\s*=\s*([+-]?\d+)\s*/\s*(\d+)', body)
    if not m or int(m.group(2)) == 0:
        return 0.0, 'brak ułamka przypisanego do cos'
    value = Fraction(int(m.group(1)), int(m.group(2)))
    if value != Fraction(4, 9):
        return 0.0, f'błędna wartość cos: {value}'
    suffix = body[m.end():]
    approx = re.search(r'(?:≈|~|≃|\b(?:okolo|około|w przybliżeniu|w przyblizeniu)\s*)\s*([+-]?\d+[.,]\d+)', suffix, re.I)
    if approx and abs(float(approx.group(1).replace(',', '.')) - 4/9) <= .0001:
        return 1.0, 'poprawny ułamek i przybliżenie'
    return 0.5, 'poprawny ułamek, brak poprawnego przybliżenia'


def _indep(text: str) -> tuple[float, str]:
    from ..util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    det = re.search(r'\b(?:det|wyznacznik)\s*(?:=|wynosi|to)\s*([+-]?\d+(?:[.,]\d+)?)', body)
    ok_det = bool(det and float(det.group(1).replace(',', '.')) == 1)
    explicit_no = re.search(r'\b(?:niezalezn\w*\s*:\s*nie|nie\s+(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*)', body)
    yes = re.search(r'\bniezalezn\w*\s*:\s*tak\b|\btak\b|\b(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*', body)
    ok_yes = bool(yes and not explicit_no)
    return (1.0 if ok_det and ok_yes else 0.0), f"det=1 {ok_det} | niezależne {ok_yes}"


def _both_products(text: str) -> tuple[float, str]:
    """A·B = [[2,1],[4,3]] oraz B·A = [[3,4],[1,2]] — kolejność ma znaczenie."""
    import re

    body = (text or "").replace(" ", "")
    if len(body) < 5:
        return 0.0, "pusta odpowiedź"
    matrices = [[float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", g)]
                for g in re.findall(r"\[\[[^\[\]]*\]\s*,\s*\[[^\[\]]*\]\]", body)]
    has_ab = [2, 1, 4, 3] in matrices
    has_ba = [3, 4, 1, 2] in matrices
    if has_ab and has_ba:
        return 1.0, "poprawnie: A·B = [[2,1],[4,3]], B·A = [[3,4],[1,2]]"
    if has_ab or has_ba:
        return 0.5, "podano tylko jeden z iloczynów (lub jeden jest błędny)"
    if not matrices:
        return 0.0, "nie rozpoznano macierzy w odpowiedzi"
    return 0.0, f"błędne macierze: {matrices[:2]}"


def _parse_matrix(group: str) -> list[float]:
    import re

    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", group)]


def _linear_system(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if not re.search(r"[xy]", body, re.I):
        return 0.0, "brak odpowiedzi x/y"
    def values(var):
        raw = re.findall(var + r"\s*=\s*([-+−]?\d+(?:[.,]\d+)?)", body, re.I)
        try:
            return [float(v.replace(",", ".").replace("−", "-")) for v in raw]
        except ValueError:
            return [float('nan')]
    xs, ys = values('x'), values('y')
    ok_x = all(abs(v - 3) < 1e-9 for v in xs) if xs else _has_numbers(body, [3])
    ok_y = all(abs(v - 1) < 1e-9 for v in ys) if ys else _has_numbers(body, [1])
    return round(0.5 * ok_x + 0.5 * ok_y, 2), f"x=3 {'ok' if ok_x else 'NIE'} | y=1 {'ok' if ok_y else 'NIE'}"


def _eigen(text: str) -> tuple[float, str]:
    """Wymaga dwóch WARTOŚCI własnych przy etykiecie λ (albo słowie 'wartość własna')."""
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    marker = re.search(r"(λ|warto[śs][ćc]i?\s*własn|warto[śs][ćc]i?\s*wlasn|eigenvalue)", body, re.I)
    if not marker:
        return 0.0, "brak etykiety λ / wartości własnych"
    tail = body[marker.start():]
    pairs = [float(x) for x in re.findall(r"λ\s*[_0-9]*\s*[:=]?\s*([-−]?\d+(?:[.,]\d+)?)", tail)]
    if not pairs:
        series = [float(x.replace(",", ".")) for x in re.findall(r"[-−]?\d+(?:[.,]\d+)?", tail)]
        pairs = series[:4]
    norm = {int(round(abs(v))) for v in pairs}
    ok = {1, 3} <= norm and not ({2, 4} <= norm)
    return (1.0 if ok else 0.0), ("poprawnie λ = 1 i 3" if ok else f"oczekiwano λ ∈ {{1, 3}}, jest {sorted(norm)}")

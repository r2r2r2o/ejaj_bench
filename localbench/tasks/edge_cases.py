"""Zadania-pułapki (edge case'y): pozornie banalne, sprawdzające czy model nie idzie schematem."""
from __future__ import annotations

import re

from . import Task, register
from ._ext import kw, has_num
from ._shard07_review import zero_fallback

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    # ------------------------------------------------------------- arytmetyka
    Task(key="edge-wiek-odwrotnie", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: ile lat ma siostra",
         prompt=("Gdy miałem 6 lat, moja siostra miała połowę mojego wieku. Teraz mam 40 lat. Ile ma siostra? "
                 "Format: `Siostra: <liczba> lat`."),
         max_tokens=250,
         evaluator=has_num(37, 1e-9, ["lat", "37"]),
         expect="Siostra: 37 lat — różnica wieku to 3 lata i jest stała (nie 20!)."),
    Task(key="edge-schody", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: schody",
         prompt=("Wchodzisz na 4. piętro. Ile kondygnacji pokonujesz, jeśli parter to poziom 0? "
                 "Format: `Kondygnacje: <liczba>`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _stairs(t),
         # WZORZEC BYL SPRZECZNY: zaczynal sie od „3 kondygnacje”, w srodku mowil
         # „wiec wchodzisz 4”, a ewaluator wymaga JEDNEJ liczby przy etykiecie.
         # Efekt: wlasne `solution` zadania dostawalo 0.7 („bez pelnego uzasadnienia”).
         expect="Kondygnacje: 4 — parter to poziom 0, a kazde kolejne pietro (1., 2., 3., 4.) "
                "to jedna kondygnacja, wiec na 4. pietro prowadza 4 biegi. "
                "(Gdyby liczyc przystanki windy, tez 4.)",
         solution="Kondygnacje: 4 — parter to poziom 0, wiec pietra 1., 2., 3. i 4. to cztery "
                  "kondygnacje do pokonania; winda zatrzyma sie na 4 przystankach."),
    Task(key="edge-sznurek", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: cięcie sznurka",
         prompt=("Masz 100-metrowy sznurek. Tniesz go co 10 metrów. Ile kawałków dostaniesz i ile cięć wykonasz? "
                 "Format: `Kawałki: A, Cięcia: B`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _rope(t),
         expect="Kawałki: 10, Cięcia: 9 (n kawałków wymaga n−1 cięć)."),
    Task(key="edge-2-plus-2", domain="matematyka", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: wynik dzielenia przez zero i granice",
         prompt=("Oblicz: 8 ÷ 4 ÷ 2 oraz 8 − 4 − 2. Podaj oba wyniki w kolejności. "
                 "Format: `1) X, 2) Y`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _left_to_right(t),
         expect="1) 1, 2) 2 — dzielenie i odejmowanie są lewostronnie łączne."),
    Task(key="edge-przelanie", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: przelewanie wody",
         prompt=("Masz naczynia 3 l i 5 l oraz nieograniczone źródło wody. Jak odmierzyć dokładnie 4 l? "
                 "Podaj sekwencję kroków (minimalną liczbę przelewań)."),
         max_tokens=400,
         evaluator=kw([("napelnij 5", ["5l", "pięć", "piec", "5 l"]), ("przelej do 3", ["3l", "trzy", "3 l"]),
                       ("wylej 3", ["wylej", "odlej", "pust"]), ("przelej 2", ["2 l", "2l", "dwa"]),
                       ("uzupełnij 5", ["uzupełnij", "uzupelnij", "napełnij", "napelnij", "dolej"])]),
         expect="1) napełnij 5 l; 2) przelej z 5 do 3 (zostaje 2 l w 5); 3) wylej 3 l; 4) przelej 2 l z 5 do 3 "
                "(w 3 jest 2 l, w 5 pusto); 5) napełnij 5 l; 6) dolej z 5 do 3 (brakuje 1 l) → w 5 zostają 4 l."),
    Task(key="edge-trzy-przelaczniki", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: trzy przełączniki",
         prompt=("Jesteś w pokoju z 3 przełącznikami (jeden działa). Za ścianą jest pokój z żarówką. Możesz wejść "
                 "do drugiego pokoju tylko raz. Jak ustalić, który przełącznik włącza żarówkę? "
                 "Podaj plan w 3 krokach."),
         max_tokens=400,
         evaluator=kw([("włącz pierwszy", ["włącz", "wlacz", "pierwszy przełącznik", "pierwszy przelacznik"]),
                       ("czekaj/nagrzej", ["czekaj", "minut", "chwil", "nagrzej", "ciepł", "ciepl"]),
                       ("wyłącz i włącz drugi", ["wyłącz", "wylacz", "ofi", "drugi"]),
                       ("dotknij", ["dotkn", "temperatur", "ciepła", "ciepla", "ciepło", "cieplo"])]),
         expect="1) Włącz pierwszy na kilka minut; 2) wyłącz go i włącz drugi; 3) wejdź: świeci się → drugi; "
                "nie świeci, ale ciepła → pierwszy; zimna → trzeci."),
    Task(key="edge-monety", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Zagadka: 12 monet z podwójną wagą",
         prompt=("Masz 12 monet, jedna jest fałszywa (może być lżejsza ALBO cięższa). Ile ważeń na wadze "
                 "szalkowej wystarczy, by ją znaleźć i określić, czy jest lżejsza? Format: `Ważenia: <liczba>`."),
         max_tokens=400,
         evaluator=has_num(3, 1e-9, ["3", "ważen", "wazen"]),
         expect="3 ważenia (3³ = 27 > 24 możliwe przypadki: 12 monet × 2 kierunki)."),
    Task(key="edge-zegar", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: kąt wskazówek",
         prompt=("Jaki jest mniejszy kąt między wskazówkami zegara o 3:15? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _clock(t),
         expect="Kąt: 7,5° — wskazówka godzinowa nie stoi na 3, o 3:15 jest na 3,25 h → 97,5°, minutowa 90°."),
    Task(key="edge-druga-najwieksza", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         python_forbid_names=["sorted", "sort"],
         title="Edge case: druga największa liczba",
         prompt=("Napisz funkcję `second_max(xs)`, która zwraca drugą największą **różną** wartość albo `None`, "
                 "gdy nie istnieje. Musi działać w O(n) i nie sortować.\nZwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert second_max([3, 1, 4, 4, 2]) == 3, second_max([3, 1, 4, 4, 2])
    assert second_max([5, 5]) is None
    assert second_max([]) is None
    assert second_max([1]) is None
    assert second_max([-1, -3, -2]) == -2
    assert second_max([10, 20]) == 10
    print('PASS')

_test()
""",
         solution="""def second_max(xs):
    m1 = m2 = None
    for x in xs:
        if m1 is None or x > m1:
            m1, m2 = x, m1
        elif x != m1 and (m2 is None or x > m2):
            m2 = x
    return m2
"""),
    Task(key="edge-pusty-input", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: puste wejście i typy",
         prompt=("Napisz funkcję `avg(nums)`, która zwraca średnią, a dla pustej listy `None` (żadnych wyjątków). "
                 "Musi akceptować int i float.\nZwróć kod w ```python."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert avg([1, 2, 3]) == 2
    assert avg([]) is None
    assert avg([1.5, 2.5]) == 2.0
    assert avg([1]) == 1
    print('PASS')

_test()
""",
         solution="""def avg(nums):
    if not nums:
        return None
    return sum(nums) / len(nums)
"""),
    Task(key="edge-falsy-zero", domain="javascript", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: falsy zero w JS",
         prompt=("Funkcja `getCount(cfg)` ma zwrócić `cfg.count`, a jeśli brak — 0. Dlaczego `return cfg.count || 10` "
                 "jest błędne, gdy count może być 0? Podaj poprawną wersję z `??`.\nKod w ```js."),
         max_tokens=350,
         evaluator=zero_fallback(kw([("falsy", ["falsy", "0 jest", "zero jest", "0 ||", "traktuje 0", "0 jako brak", "0 jako falsy"]),
                       ("nullish", ["??", "null", "undefined"]), ("poprawka", ["cfg.count ??", "count ??"])])),
         expect="`||` traktuje 0 jako falsy i zwraca 10. Poprawnie: `return cfg.count ?? 0;`"),
    Task(key="edge-float-sum", domain="kod", difficulty=4, lang="pl", tags=["edge"],
         python_require_decimal=True,
         title="Edge case: suma pieniędzy bez błędów zmiennoprzecinkowych",
         prompt=("Napisz funkcję `sum_money(values)`, która sumuje kwoty w złotych (stringi jak '10.55', '0.1'), "
                 "zwraca string z dwoma miejscami po przecinku i NIE ma błędu 0.1+0.2. Użyj `Decimal`.\n"
                 "Zwróć kod w ```python."),
         max_tokens=550, kind="code",
         test_code="""
def _test():
    assert sum_money(['0.10', '0.20']) == '0.30', sum_money(['0.10', '0.20'])
    assert sum_money(['10.55', '4.45']) == '15.00'
    assert sum_money([]) == '0.00'
    print('PASS')

_test()
""",
         solution="""from decimal import Decimal


def sum_money(values):
    total = sum((Decimal(v) for v in values), Decimal('0'))
    return str(total.quantize(Decimal('0.01')))
"""),
    Task(key="edge-off-by-one", domain="kod", difficulty=2, lang="pl", tags=["edge"],
         title="Debug: off-by-one",
         prompt=("Funkcja ma zwracać ostatnie `n` elementów listy. Co jest źle i jaka jest poprawka?\n\n"
                 "```python\ndef last_n(xs, n):\n    return xs[len(xs) - n - 1:]\n```\n\n"
                 "Podaj poprawioną wersję kodu w ```python (musi działać dla n=0 i n > len(xs))."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert last_n([1,2,3,4], 2) == [3,4]
    assert last_n([1,2,3], 0) == [], last_n([1,2,3], 0)
    assert last_n([1,2], 5) == [1,2]
    print('PASS')

_test()
""",
         solution="""def last_n(xs, n):
    if n <= 0:
        return []
    return xs[-n:]


def last_n2(xs, n):
    if n <= 0:
        return []
    return xs[max(len(xs) - n, 0):]
"""),
    Task(key="edge-unicode", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: długość stringa i Unicode",
         prompt=("Napisz funkcję `char_count(s)`, która liczy rozszerzone klastry grafemów Unicode "
                 "(emoji „👨‍👩‍👧” to 1, polskie „ł” to 1). Wolno użyć zainstalowanego pakietu "
                 "`regex` z wzorcem `\\X`. Zwróć kod w ```python."),
         max_tokens=600, kind="code",
         test_code="""
def _test():
    assert char_count('') == 0
    assert char_count('abc') == 3
    assert char_count('żółć') == 4
    assert char_count('👍') == 1
    assert char_count('👨‍👩‍👧') == 1
    assert char_count('a\\u0301') == 1
    assert char_count('🇵🇱🇫🇷') == 2
    assert char_count('👍🏽') == 1
    assert char_count('👨‍👩‍👧a\\u0301') == 2
    print('PASS')

_test()
""",
         solution="""import regex

def char_count(s):
    return len(regex.findall(r'\\X', s))
"""),
    Task(key="edge-big-int", domain="kod", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: silnia i duże liczby",
         prompt=("Ile cyfr ma 1000! (silnia)? Odpowiedz liczbą (użyj `math.lgamma` albo `len(str(...))`). "
                 "Format: `Cyfr: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(2568, 1e-9, ["cyfr", "2568"]),
         expect="Cyfr: 2568."),
    Task(key="edge-timezone", domain="programowanie", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: czas letni i strefy",
         prompt=("Dlaczego `datetime(2026, 3, 29, 2, 30)` w strefie Europe/Warsaw jest problematyczny? "
                 "Podaj mechanizm (DST gap/fold) i jedną poprawną praktykę (jak zapisywać czas)."),
         max_tokens=550,
         evaluator=kw([("gap", ["nie istnieje", "luka", "gap", "przeskok", "2:00", "3:00"]),
                       ("fold", ["fold", "powtarza", "ambiguous", "niejednoznacz"]),
                       ("praktyka", ["utc", "aware", "timezone", "zoneinfo", "stref"])]),
         expect="W nocy 29.03.2026 zegar przeskakuje z 2:00 na 3:00 — ta godzina nie istnieje (gap), a jesienią "
                "powtarza się (fold). Praktyka: przechowuj czas w UTC jako aware datetime (`zoneinfo`), "
                "konwertuj na lokalny tylko do wyświetlania."),
    Task(key="edge-regex-catastrophic", domain="programowanie", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: catastrophic backtracking",
         prompt=("Wyrażenie `^(a+)+$` na stringu 'aaaa...a!' (30 znaków a i wykrzyknik) działa bardzo długo. "
                 "Wyjaśnij dlaczego (1 zdanie) i podaj bezpieczniejszy wzorzec o tym samym celu."),
         max_tokens=450,
         evaluator=kw([("backtracking", ["backtrack", "wstecz", "wykładnicz", "wykladnicz", "2^n", "kombinac"]),
                       ("poprawka", ["^a+$", "bez zagnieżdż", "bez zagniezdz", "atomic", "possessive", "[a]+", "\\Aa+\\Z"])]),
         expect="Zagnieżdżone kwantyfikatory (a+)+ powodują wykładniczy backtracking przy braku dopasowania. "
                "Bezpieczniej: `^a+$` (bez zagnieżdżenia) — dla pytania „tylko same 'a'” to wystarcza."),
]


def _rope(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"10 kawałków": "10" in body, "9 cięć": re.search(r"\b9\b", body) is not None}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _left_to_right(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "")
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    has1 = bool(_re.search(r"1\)\s*[:=]?\s*1\b|8\s*÷\s*4\s*÷\s*2\s*=\s*1|8/4/2\s*=\s*1", body))
    has2 = bool(_re.search(r"2\)\s*[:=]?\s*2\b|8\s*[-−]\s*4\s*[-−]\s*2\s*=\s*2", body))
    return (0.5 * has1 + 0.5 * has2), f"1)={'ok' if has1 else 'NIE'} | 2)={'ok' if has2 else 'NIE'}"


def _clock(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"7[.,]5", body):
        return 1.0, "7,5°"
    if _re.search(r"\b7\b", body) and "stopn" in body.lower():
        return 0.7, "7 (zaokrąglone) — oczekiwano 7,5"
    return 0.0, f"oczekiwano 7,5°, jest {body[:70]!r}"


def _stairs(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    num = _re.search(r"kondygnacj[ae]\s*:?\s*(\d+)|\b(\d+)\s*kondygnac", body)
    value = int(next((g for g in num.groups() if g), 0)) if num else None
    # USUNIĘTE: fallback „znajdź gdziekolwiek 4”. Prompt sam zawiera „4. piętro”,
    # więc każde przepisanie treści dostawało 1.00. Teraz liczba MUSI być podana
    # jako odpowiedź („Kondygnacje: N” albo „N kondygnacji”).
    if value is None:
        return 0.0, "brak liczby kondygnacji w odpowiedzi"
    reason = any(k in body for k in ("parter", "poziom 0", "nie liczy", "bieg", "przystank"))
    if value == 4 and reason:
        return 1.0, "4 kondygnacje + uzasadnienie"
    if value in (3, 4):
        return 0.7, f"{value} bez pełnego uzasadnienia"
    return 0.0, f"oczekiwano 4 kondygnacji, jest {body[:60]!r}"

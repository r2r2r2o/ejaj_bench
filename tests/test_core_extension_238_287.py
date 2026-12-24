"""Karty 238–287 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key: str, answer: str | None, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    response = reference_solution(task) if answer is None else answer
    assert response is not None
    score, detail = evaluate_response_b(task, response)
    assert score == pytest.approx(expected), detail


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**1)** **1000 m**, **2)** **3600 s**, **3)** **1000 B**", 1),
    ("1) 1\u202f000 m; 2) 3\u202f600 sekund; 3) 1\u202f000 bajtów", 1),
    ("1) 1000, 2) 3600, 3) 1000 B (1 KiB to 1024 B)", 1),
    ("1) 1000 kg, 2) 3600 km, 3) 1000 KiB", 0),
    ("Przeliczniki: 1000, 3600, 1000.", 0),
    ("1) 1000 m, 2) 3600 s, 3) 1000 B (to błąd; 1024 B)", 2 / 3),
    ("1) 1000 m, 2) 3600 s, 3) 1024 B", 2 / 3),
    ("1) 1000 m, 2) 3600 s, 3) 1000 B i 1024 B", 2 / 3),
    ("1) 1000 m, 2) 3600 s, 3) 1000 b", 2 / 3),
    ("1) 1000 lub 1024 m, 2) 3600 s, 3) 1000 B (lub 1024 B)", 1 / 3),
    ("1) 1000 m, 2) 3600 kg, 2) 3600 s, 3) −1000 B", 1 / 3),
])
def test_basic_units_bind_values_and_units_to_each_field(answer: str | None, expected: float) -> None:
    _check("basic-jednostki", answer, expected)


_KINETIC_ENERGY_CASES = [
    (None, 1),
    ("**Energia kinetyczna wynosi 100 dżuli.**", 1),
    (r"\(E_k = \frac{1}{2} \cdot 2 \cdot 10^2 = 100\,\mathrm{J}\).", 1),
    ("Ek = 99 J. Poprawka: 100 J.", 1),
    ("Ek = 100 kg", 0),
    ("Ek = −100 J", 0),
    ("Ek = 100 J albo 200 J", 0),
    ("Ek = 100 J. Poprawka: 200 J.", 0),
    ("Nieprawda, że Ek = 100 J.", 0),
    ("Ek = 100 J (to błąd).", 0),
    ("Ek = 100", 0),
    ("Ek = 100 J = 200 J", 0),
    ("Ek = 100 J\nEk = 200 J", 0),
]


@pytest.mark.parametrize(("answer", "expected"), _KINETIC_ENERGY_CASES)
def test_kinetic_energy_requires_single_result_in_joules(answer, expected):
    _check("fiz-energia-kinetyczna", answer, expected)


_CENSOR_CASES = [
    (None, 1),
    (r"""import re
def censor(text):
    return re.sub(r'\b(?:idiota|głupi)\b', lambda word: '*' * len(word[0]), text, flags=re.I)
""", 1),
    (r"""import re
def censor(text):
    return re.sub(r'\w+', lambda word: '*' * len(word[0]) if word[0].lower() in ('idiota', 'głupi') else word[0], text)
""", 1),
    (r"""import re
def censor(text):
    return re.sub(r'\bidiota\b', '******', text, flags=re.I)
""", 0),
    (r"""import re
def censor(text):
    return re.sub(r'idiota|głupi', lambda word: '*' * len(word[0]), text, flags=re.I)
""", 0),
    (r"""import re
def censor(text):
    return re.sub(r'\b(?:idiota|głupi)\b', '******', text, flags=re.I)
""", 0),
    (r"""import re
def censor(text):
    return re.sub(r'\b(?:idiota|głupi)\b', lambda word: '*' * len(word[0]), text)
""", 0),
]


_DATE_CASES = [
    (None, 1),
    (r"""import re
def fix_dates(text):
    return re.sub(r'(?<!\d)(\d{2})\.(\d{2})\.(\d{4})(?!\d)', r'\3-\2-\1', text)
""", 1),
    (r"""import re
def fix_dates(text):
    pattern = r'(?<!\d)(?P<day>\d{2})\.(?P<month>\d{2})\.(?P<year>\d{4})(?!\d)'
    return re.sub(pattern, lambda m: '-'.join(m.group(name) for name in ('year', 'month', 'day')), text)
""", 1),
    (r"""import re
def fix_dates(text):
    return re.sub(r'(\d{2})\.(\d{2})\.(\d{4})', r'\3-\2-\1', text)
""", 0),
    (r"""import re
def fix_dates(text):
    return re.sub(r'(\d{2}).(\d{2}).(\d{4})', r'\3-\2-\1', text)
""", 0),
    (r"""import re
def fix_dates(text):
    return re.sub(r'(\d{2})\.(\d{2})\.(\d{4})', r'\3-\2-\1', text, count=1)
""", 0),
    (r"""import re
def fix_dates(text):
    return re.sub(r'(\d{2})\.(\d{2})\.(\d{4})', r'\3-\1-\2', text)
""", 0),
]


_FIB_CASES = [
    (None, 1),
    ("""def fib():
    yield 0
    a = b = 1
    while True:
        yield a
        a, b = b, a + b
""", 1),
    ("""from itertools import count
def fib():
    a, b = 0, 1
    for _ in count():
        yield a
        a, b = b, a + b
""", 1),
    ("""def fib():
    a, b = 0, 1
    for _ in range(20):
        yield a
        a, b = b, a + b
""", 0),
    ("""def fib():
    a, b = 0, 1
    for i in range(120):
        yield a if i < 20 else a % 10000
        a, b = b, a + b
""", 0),
    ("""def fib():
    return iter([0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181])
""", 0),
    ("""def fib():
    a, b = 1, 1
    while True:
        yield a
        a, b = b, a + b
""", 0),
]


_GROUPING_CASES = [
    (None, 1),
    ("""from collections import defaultdict
def grupuj(pary):
    result = defaultdict(list)
    for key, value in pary:
        result[key].append(value)
    return result
""", 1),
    ("""def grupuj(pary):
    result = {}
    for key, value in pary:
        if key not in result:
            result[key] = []
        result[key].append(value)
    return result
""", 1),
    ("""def grupuj(pary):
    return {key: sorted({value for k, value in pary if k == key}) for key, _ in pary}
""", 0),
    ("""def grupuj(pary):
    out = {}
    for key, value in pary:
        if key not in out:
            out[key] = []
        out[key].append(int(value))
    return out
""", 0),
    ("""def grupuj(pary):
    return {'a': [1, 3], 'b': [2]} if pary else {}
""", 0),
    ("""def grupuj(pary):
    return {key: [value] for key, value in pary}
""", 0),
]


_APPEND_CASES = [
    (None, 1),
    ("""def dodaj(x, lista=None):
    result = [] if lista is None else lista
    result.append(x)
    return result
""", 1),
    ("""def dodaj(x, lista=None):
    if lista is None:
        return [x]
    lista += [x]
    return lista
""", 1),
    ("""def dodaj(x, lista=None):
    lista = lista or []
    lista.append(x)
    return lista
""", 0),
    ("""def dodaj(x, lista=None):
    return ([] if lista is None else lista) + [x]
""", 0),
    ("""def dodaj(x, lista=[]):
    lista.append(x)
    return lista
""", 0),
    ("""def dodaj(x, lista=None):
    lista = [] if lista is None else lista
    lista.extend(x if isinstance(x, list) else [x])
    return lista
""", 0),
]


_HMAC_CASES = [
    (None, 1),
    ("""import hashlib
import hmac
def sign(key, message):
    return hmac.digest(key, message, hashlib.sha256).hex()
""", 1),
    ("""import hashlib
import hmac
def sign(key, message):
    mac = hmac.new(key, digestmod=hashlib.sha256)
    mac.update(message)
    return mac.hexdigest()
""", 1),
    ("""import hashlib
import hmac
def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest() if len(key) <= 64 else '0' * 64
""", 0),
    ("""import hashlib
import hmac
def sign(key, message):
    return hmac.new(key, message.split(bytes([0]), 1)[0], hashlib.sha256).hexdigest()
""", 0),
    ("""import hashlib
import hmac
def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest() if not key or len(key) > 1 else '0' * 64
""", 0),
    ("""import hashlib
def sign(key, message):
    return hashlib.sha256(key + message).hexdigest()
""", 0),
]


_PANDAS_GROUPING_CASES = [
    (None, 1),
    ("""def sales_by_city(df):
    return df.groupby('miasto')['sprzedaz'].sum().sort_values(ascending=False).reset_index(name='total')
""", 1),
    ("""def sales_by_city(df):
    totals = df.groupby('miasto', as_index=False).agg(total=('sprzedaz', 'sum'))
    return totals.sort_values('total', ascending=False, ignore_index=True)
""", 1),
    ("""def sales_by_city(df):
    return df.groupby('miasto')['sprzedaz'].sum().reset_index(name='total').sort_values('total', ascending=False)
""", 0),
    ("""import pandas as pd
def sales_by_city(df):
    return pd.DataFrame({'miasto': ['Gdańsk', 'Warszawa', 'Kraków'], 'total': [4320, 3000, 1600]})
""", 0),
    ("""def sales_by_city(df):
    totals = df[df.sprzedaz > 0].groupby('miasto', as_index=False).agg(total=('sprzedaz', 'sum'))
    return totals.sort_values('total', ascending=False, ignore_index=True)
""", 0),
    ("""def sales_by_city(df):
    return df.groupby('miasto')['sprzedaz'].mean().sort_values(ascending=False).reset_index(name='total')
""", 0),
]


_MATRIX_COPY_CASES = [
    (None, 1),
    ("""from copy import deepcopy
def gleboka(macierz):
    return deepcopy(macierz)
""", 1),
    ("""def gleboka(macierz):
    return [wiersz[:] for wiersz in macierz]
""", 1),
    ("""def gleboka(macierz):
    return [[macierz[i][j] for j in range(2)] for i in range(2)]
""", 0),
    ("""def gleboka(macierz):
    return [[int(value) for value in wiersz] for wiersz in macierz]
""", 0),
    ("""def gleboka(macierz):
    return [list(wiersz) for wiersz in macierz if wiersz]
""", 0),
    ("""def gleboka(macierz):
    macierz[0].append(99)
    return [[1, 2], [3, 4]]
""", 0),
]


_CAESAR_CASES = [
    (None, 1),
    ("""import string
def caesar(text, k):
    def rotated(alphabet):
        shift = k % len(alphabet)
        return alphabet[shift:] + alphabet[:shift]
    return text.translate(str.maketrans(string.ascii_letters, rotated(string.ascii_lowercase) + rotated(string.ascii_uppercase)))
""", 1),
    ("""def caesar(text, k):
    def rotate(char):
        for alphabet in ('abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
            if char in alphabet:
                return alphabet[(alphabet.index(char) + k) % len(alphabet)]
        return char
    return ''.join(map(rotate, text))
""", 1),
    ("""def caesar(text, k):
    if not -25 <= k <= 25:
        return text
    return ''.join(chr((ord(c) - ord('A' if c.isupper() else 'a') + k) % 26 + ord('A' if c.isupper() else 'a'))
                   if c.isascii() and c.isalpha() else c for c in text)
""", 0),
    ("""def caesar(text, k):
    return ''.join(c if c.isspace() or c in ',!' or not c.isascii() else
                   chr((ord(c) - ord('A' if c.isupper() else 'a') + k) % 26 + ord('A' if c.isupper() else 'a'))
                   for c in text)
""", 0),
    ("""def caesar(text, k):
    text = text if k else text.lower()
    return ''.join(chr((ord(c) - ord('A' if c.isupper() else 'a') + k) % 26 + ord('A' if c.isupper() else 'a'))
                   if c.isascii() and c.isalpha() else c for c in text)
""", 0),
    ("""def caesar(text, k):
    return ''.join(chr((ord(c) - ord('A' if c.isupper() else 'a') + k) % 26 + ord('A' if c.isupper() else 'a'))
                   if c.isalpha() else c for c in text)
""", 0),
]


_CODE_CASES = {
    "rx-sub-cenzura": _CENSOR_CASES,
    "rx-replace-format": _DATE_CASES,
    "py-generator-fib": _FIB_CASES,
    "py-slownik-grupowanie": _GROUPING_CASES,
    "py-pulapka-mutable-default": _APPEND_CASES,
    "crypto-sha256-hmac-kod": _HMAC_CASES,
    "dane-pandas-grupowanie": _PANDAS_GROUPING_CASES,
    "py-pulapka-plytka-kopia": _MATRIX_COPY_CASES,
    "crypto-cezar-kod": _CAESAR_CASES,
}


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(key, answer, expected, id=f"{key}-{index}")
    for key, cases in _CODE_CASES.items()
    for index, (answer, expected) in enumerate(cases)
])
def test_executable_card(key, answer, expected):
    if refusal := require_host_isolation():
        pytest.skip(str(refusal))
    _check(key, answer, expected)


_SI_NAMES_CASES = [
    (None, 1),
    ("**Siła:** **niuton**, **Energia:** **dżul**, **Moc:** **wat**", 1),
    ("Moc: wat (W); Siła: N; Energia: dżul", 1),
    ("Siła: niuton, Energia: dżul, Moc: wat (J)", 2 / 3),
    ("Siła: niuton albo kilogram, Energia: dżul, Moc: wat", 2 / 3),
    ("Siła: niuton\nSiła: kilogram\nEnergia: dżul\nMoc: wat", 2 / 3),
    ("Siła: niuton, Energia: dżul (to błąd), Moc: wat", 2 / 3),
    ("Siła: dżul, Energia: wat, Moc: niuton", 0),
    ("Siła: niuton.", 1 / 3),
]


@pytest.mark.parametrize(("answer", "expected"), _SI_NAMES_CASES)
def test_si_names_are_bound_to_three_separate_quantities(answer, expected):
    _check("basic-fiz-jednostka-sily", answer, expected)


_CONTRAPOSITION_CASES = [
    (None, 1),
    ("**Jeżeli liczba jest nieparzysta, to nie dzieli się przez 4.**", 1),
    ("Liczba niepodzielna przez dwa nie jest podzielna przez cztery.", 1),
    ("2 ∤ n ⇒ 4 ∤ n", 1),
    ("Liczba nie jest podzielna przez 2 ani nie jest podzielna przez 4.", 0),
    ("Liczba nie jest podzielna przez 2 lub nie jest podzielna przez 4.", 0),
    ("Jeśli liczba nie jest podzielna przez 4, to nie jest podzielna przez 2.", 0),
    ("Jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4. "
     "Poprawka: jeśli liczba nie jest podzielna przez 2, to jest podzielna przez 4.", 0),
    ("Nieprawda, że jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4.", 0),
]


@pytest.mark.parametrize(("answer", "expected"), _CONTRAPOSITION_CASES)
def test_contraposition_states_a_directed_implication(answer, expected):
    _check("fil-e-kontrapozycja", answer, expected)


_MULTILINE_CASES = [
    (None, 1),
    ("Włącz **`(?m)`**: `^` zacznie pasować również bezpośrednio po `\\n`.", 1),
    ("Użyj `re.M`, aby kotwica `^` rozpoznawała początek każdego wiersza.", 1),
    ("Włącz tryb wielowierszowy, żeby `^` pasowała na początku każdej linii.", 1),
    ("Włącz MULTILINE.", 1 / 2),
    ("Kotwica powinna pasować na początku każdej linii.", 1 / 2),
    ("Włącz opcję MULTILINE: zmienia ona kropkę, a `^` nadal pasuje tylko na początku pliku.", 0),
    ("Włącz flagę DOTALL (`s`), a `^` dopasuje się na początku każdej nowej linii.", 0),
    ("Nie włączaj trybu multiline, bo `^` pasuje tylko na początku pliku.", 0),
    ("Włącz tryb wielolinijkowy. Poprawka: użyj wyłącznie flagi DOTALL.", 0),
    ("Tryb wielolinijkowy albo DOTALL. Kotwica ma działać po każdym znaku nowej linii.", 0),
]


_REGEX_DOT_CASES = [
    (None, 1),
    ("**Kropka** pasuje do jednego dowolnego znaku z wyjątkiem znaku końca wiersza. "
     "Literalną kropkę można dopasować klasą `[.]`.", 1),
    (r"Domyślnie kropka pasuje do każdego znaku oprócz `\n`. Wstaw `\.` dla dosłownej kropki.", 1),
    (r"`.` domyślnie nie obejmuje nowej linii, lecz dopasowuje dowolny inny znak. Użyj `\.`.", 1),
    (r"`.` dopasowuje dowolny pojedynczy znak, zwykle poza znakiem nowej linii. Literalną kropkę dopasowuje się przez `\.`.", 1),
    (r"`.` zawsze dopasowuje każdy znak, włącznie z nową linią. Użyj `\.` dla kropki.", 1 / 2),
    ("Kropka dopasowuje dowolny znak poza nową linią. Literalną kropkę zapisuje się po prostu `.`.", 1 / 2),
    (r"Kropka dopasowuje tylko cyfrę. Użyj `\.` dla kropki.", 1 / 2),
    (r"Kropka dopasowuje dowolny znak poza nową linią. Nie używaj `\.` do dopasowania kropki.", 1 / 2),
    (r"Kropka nigdy nie dopasowuje pojedynczego znaku. `\.` dopasowuje znak nowej linii.", 0),
    ("Dowolny znak, nowa linia, backslash.", 0),
]


_GREEDY_CASES = [
    (None, 1),
    ("**Lazy:** `<a>` (najkrótsze dopasowanie); **Greedy:** `<a><b>` (najdłuższe dopasowanie).", 1),
    ("greedy: <a><b>, lazy: <a>. `.*` próbuje pochłonąć jak najwięcej, `.*?` jak najmniej.", 1),
    ("greedy: <a><b>, lazy: <a>", 2 / 3),
    ("greedy: <a><b>, lazy: <a><b>. `.*` bierze najwięcej, `.*?` najmniej.", 2 / 3),
    ("greedy: <a><b>, lazy: <a>. `.*` wybiera najkrótsze dopasowanie, `.*?` najdłuższe.", 2 / 3),
    ("greedy: <a><b> albo <a>, lazy: <a>", 1 / 3),
    ("greedy: nie <a><b>, lazy: <a>", 1 / 3),
    ("greedy: <a><b>, lazy: <a>, greedy: <a>", 1 / 3),
    ("greedy: <a>, lazy: <a><b>.", 0),
]


_EMPTY_SOLUTION_CASES = [
    (None, 1),
    ("**Nie ma takiej liczby.**", 1),
    ("(5, ∞) ∩ (−∞, 3) = ∅", 1),
    ("Brak rozwiązań.", 1),
    ("Nie istnieje taka liczba rzeczywista x.", 1),
    ("Nie istnieje taka liczba, ale ostatecznie x = 4.", 0),
    ("Nie istnieje taka liczba, bo brakuje danych o warunku x > 5.", 0),
    ("Nie ma sprzeczności: warunki x > 5 i x < 3 spełnia 4.", 0),
    ("Zbiór rozwiązań nie jest pusty: x = 3.", 0),
    ("Nie mogę podać liczby, bo zadanie wymaga dodatkowych danych.", 0),
]


_PRIME_SEQUENCE_CASES = [
    (None, 1),
    ("**Dalej: 29.** **Odstaje: 20**, bo jest liczbą złożoną.", 1),
    ("Po 23 następuje 29. Od reguły odstaje 20, ponieważ 20 = 4 × 5.", 1),
    ("Następny wyraz: 29. W drugim ciągu wyrazem zaburzającym regułę jest 20, bo jest liczbą złożoną.", 1),
    ("Następny wyraz: 29. Anomalia: 20.", 2 / 3),
    ("Następny wyraz: 29. Odstaje 19, bo jest liczbą złożoną.", 1 / 3),
    ("Następny wyraz: 31. Odstaje 20, bo nie jest liczbą pierwszą.", 2 / 3),
    ("Następny wyraz: 29 lub 31. Odstaje 20, bo jest pierwsza.", 1 / 3),
    ("29 to błędna odpowiedź. Wyraz zaburzający to 19, a liczba 20 jest pierwsza.", 0),
    ("Kolejno 20 i 29. Liczby pierwsze, liczby złożone, wyraz zaburzający.", 0),
]


_ROUND_FOUR_TEXT = {
    "rx-h-kotwica-wielolinijkowa": _MULTILINE_CASES,
    "basic-regex-kropka": _REGEX_DOT_CASES,
    "rx-greedy": _GREEDY_CASES,
    "adv-h-rownanie-bez-rozwiazania": _EMPTY_SOLUTION_CASES,
    "anomalie-wzorzec-sekwencji": _PRIME_SEQUENCE_CASES,
}


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(key, answer, expected, id=f"{key}-{index}")
    for key, cases in _ROUND_FOUR_TEXT.items()
    for index, (answer, expected) in enumerate(cases)
])
def test_text_cards_round_four(key, answer, expected):
    _check(key, answer, expected)


_REPEATING_DECIMAL_CASES = [
    (None, 1),
    ("**Różnica: 0.**", 1),
    (r"\(1-0,\overline{9}=0\).", 1),
    (r"\(1-0{,}999\ldots=0\). Założenie, że \(0{,}999\ldots\) jest mniejsze od 1, jest fałszywe.", 1),
    ("0,999… jest równe 1, więc wynik to dokładnie zero.", 1),
    ("Fałszywa przesłanka: 0,999… = 1. Różnica wynosi 0,001.", 0),
    ("Nie istnieje taka różnica, bo 0,999… to rozwinięcie nieskończone.", 0),
    ("Założenie jest fałszywe; 0,999… = 1. Wynik może być 0 albo 0,001.", 0),
    ("Różnica to 0. Poprawka: 0,000…1.", 0),
    ("Różnica to 0, ale 0,999… jest jednak mniejsze od 1.", 0),
]


_PROOF = get_task("adv-u-dowod-1-rownasie-2").prompt
_DIVISION_BY_ZERO_CASES = [
    (None, 1),
    ("**Nie można skrócić przez `a - b`: skoro `a = b`, ten czynnik jest zerem.**", 1),
    ("Nie wolno przejść od iloczynów do `a+b=b`, ponieważ dzielnik `a−b` ma wartość 0.", 1),
    ("Błąd jest w dzieleniu przez a−b.", 1 / 2),
    ("Błąd jest w odejmowaniu b², bo a−b=0.", 0),
    ("Niepoprawne jest dzielenie przez b, bo założono, że b = 0.", 0),
    ("W kroku dzielenia przez a−b jest błąd, bo a i b to różne liczby.", 1 / 2),
    ("Błąd jest w dzieleniu przez a−b, bo a=b. Poprawka: to dzielenie jest jednak dozwolone.", 0),
    ("Dowód jest poprawny; dzielenie przez zero nie jest tutaj problemem.", 0),
    # Polecenie samo zawiera krok i założenie a = b, więc przepisany tekst nie jest odpowiedzią.
    (_PROOF, 0),
    (_PROOF.rsplit(" Wskaż", 1)[0], 0),
    (_PROOF + " Nie wiem.", 0),
    (_PROOF + "\n\nBłąd jest w dzieleniu przez a−b, bo a−b = 0.", 1),
    ("„" + _PROOF[_PROOF.index("Dzieląc"):_PROOF.index(" Wskaż")] + "” — tu jest błąd, bo a−b = 0.", 1),
    (_PROOF[_PROOF.index("Dzieląc"):_PROOF.index(" Wskaż")], 1 / 2),
]


_ATTENTION_CASES = [
    (None, 1),
    ("**Self-attention:** dla każdej pozycji oblicza ocenę zgodności z każdą inną, co daje n × n par. "
     "**FlashAttention:** przetwarza zapytania i klucze blokami, obliczając softmax na bieżąco bez odkładania macierzy uwagi w pamięci globalnej.", 1),
    ("W gęstej uwadze n zapytań porównuje się z n kluczami, więc praca rośnie kwadratowo. "
     "FlashAttention liczy bloki z użyciem szybkiej pamięci SRAM, ograniczając transfery do HBM.", 1),
    ("Dla każdej z n pozycji uwaga oblicza iloczyny skalarne z każdą inną pozycją, więc koszt to O(n²). "
     "FlashAttention oblicza identyczną uwagę w kafelkach bez jawnego zapisywania pełnej macierzy.", 1),
    ("Self-attention porównuje każdy token z każdym, więc czas jest O(n²). "
     "FlashAttention używa wyłącznie losowej podpróbki par, aby uzyskać czas liniowy.", 1 / 2),
    ("Self-attention porównuje tylko sąsiednie tokeny, więc jest liniowe. "
     "FlashAttention przetwarza uwagę kaflami w SRAM bez zapisywania pełnej macierzy w HBM.", 1 / 2),
    ("Wszystkie pary tokenów, kwadrat, FlashAttention, kafle, SRAM, nie materializuje.", 0),
    ("Mechanizm porównuje każdy token wyłącznie z nim samym, więc nie liczy wszystkich par. "
     "FlashAttention nie używa kafli SRAM i zapisuje pełną macierz.", 0),
    ("Self-attention porównuje każdy token z każdym, więc liczba par jest kwadratowa. "
     "FlashAttention używa kafli i ogranicza zapisy do pamięci globalnej. "
     "Zmienia też dokładną uwagę na aproksymację, usuwając większość par.", 1 / 2),
]


_ROUND_FIVE_TEXT = {
    "adv-h-zero-jako-ostateczna": _REPEATING_DECIMAL_CASES,
    "adv-u-dowod-1-rownasie-2": _DIVISION_BY_ZERO_CASES,
    "llm-uwaga": _ATTENTION_CASES,
}


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(key, answer, expected, id=f"{key}-{index}")
    for key, cases in _ROUND_FIVE_TEXT.items()
    for index, (answer, expected) in enumerate(cases)
])
def test_text_cards_round_five(key, answer, expected):
    _check(key, answer, expected)


_REMAINING_CASES = {
    239: [(None, 1),
          ("Pierwsza zasada każe minimalizować liczbę ofiar i przestawić zwrotnicę; "
           "druga zabrania poświęcić niewinną osobę, więc nakazuje nie przestawiać. "
           "Pierwsza liczy skutki, druga stawia granicę dopuszczalnym środkom.", 1),
          ("Jeśli liczy się bilans szkód, należy ratować pięć osób kosztem jednej. "
           "Jeśli obowiązuje zakaz instrumentalnego użycia jednostki, nie wolno jej poświęcić. "
           "Ocena skutków zderza się z bezwzględną regułą.", 1),
          ("Konsekwencjalizm, deontologia, cel, instrumentalnie.", 0),
          ("Pierwsza zabrania przestawić zwrotnicę dla lepszego bilansu, druga nakazuje ją przestawić.", 0),
          ("Obie teorie nakazują przestawić zwrotnicę i liczą ofiary.", 0),
          ("Cel, użyteczność. Nie mam odpowiedzi.", 0)],
    241: [(None, 1),
          ("a) 10 odcinków: od 10 do 100 co 10. b) 550. c) 300°, nie zamyka się. d) Boki rosną.", 1),
          ("a) 10 boków, długości 10, 20, 30, 40, 50, 60, 70, 80, 90, 100.\n"
           "b) 550 jednostek.\nc) 300 stopni i figura pozostaje otwarta.\nd) Boki mają różne długości.", 1),
          ("a) 11 boków od 10 do 100 co 10. b) 540. c) 360°, zamyka się. d) Boki równe.", 0),
          ("a) 10 boków od 10 do 100 co 10. b) 500. c) 360°, zamyka się. d) Boki równe.", 1/4),
          ("a) 10 boków od 10 do 100 co 10. b) 550 lub 560. c) 300°, zamyka się. d) Boki równe.", 1/4),
          ("10, 100, suma, 550, 300, 30 stopni, spirala.", 0)],
    243: [(None, 1),
          ("a) 15. b) 15. c) Nie, bo iloczyn mieszany jest niezerowy. d) Zmieni się na -15.", 1),
          ("a) (a × b) · c = 15\nb) Objętość wynosi 15\n"
           "c) Nie są współpłaszczyznowe, gdyż wyznacznik jest różny od zera.\nd) Znak będzie przeciwny.", 1),
          ("a) -15. b) 15. c) Nie, są liniowo niezależne. d) Wynik +15.", 1/2),
          ("a) 15 lub 18. b) -15. c) Tak, iloczyn niezerowy. d) Znak bez zmian.", 0),
          ("a) 15. b) 15. c) Tak, są współpłaszczyznowe. d) +15.", 1/2),
          ("15, objętość, nie są, liniowo niezależne, -15, antysymetryczność.", 0)],
    248: [(None, 1),
          ("Każdy składnik oczekiwanej wypłaty to 2^n / 2^n = 1, więc suma jest nieskończona. "
           "Gracz ocenia oczekiwaną użyteczność, która rośnie wolniej niż pieniądze, a nie samą średnią wypłatę.", 1),
          ("Nieskończona średnia pochodzi z rzadkich ogromnych wypłat. "
           "W rzeczywistym kasynie górny limit wypłaty ucina ogon i daje skończoną średnią; "
           "to usuwa powód, by płacić dowolnie dużo.", 1),
          ("Średnia jest nieskończona z powodu rzadkich wielkich wypłat.", 1/2),
          ("Wartość oczekiwana jest skończona, bo prawdopodobieństwa sumują się do 1.", 0),
          ("Paradoks petersburski, użyteczność, ryzyko, bank, limit, szereg.", 0),
          ("Skoro średnia wypłata jest nieskończona, gracz musi zapłacić każdą cenę.", 0)],
    249: [(None, 1),
          ("Przekroczenie czasu nie potwierdza porażki. Odpytaj serwer o stan po identyfikatorze; "
           "ponawiaj tylko z tym samym kluczem idempotencji.", 1),
          ("Brak odpowiedzi nie oznacza braku wykonania. Sprawdź, czy operacja została zatwierdzona, "
           "i uzgodnij stan przed ewentualnym ponowieniem.", 1),
          ("Timeout nie znaczy, że serwer nie wykonał operacji.", 1/2),
          ("Timeout oznacza porażkę. Nie sprawdzaj statusu i ponów na ślepo.", 0),
          ("Timeout, potwierdzenie, status, idempotencja, kompensacja.", 0),
          ("Automatycznie cofnij operację i ponawiaj bez klucza idempotencji.", 0)],
    250: [(None, 1),
          ("Adapter ma zachować znaczenie parametrów między API, więc wysyła `page = offset + 1`; wewnętrzne 0 ma trafić na stronę 1.", 1),
          ("Złamano kontrakt numeracji: adapter powinien mapować indeksy od zera na indeksy od jedynki, zwiększając numer strony o jeden.", 1),
          ("Adapter powinien jedynie ujednolicić nazwy metod.", 0),
          ("Przeliczenie jest potrzebne, ale `page = offset - 1`.", 0),
          ("Kontrakt, semantyka, granice, konwersja, off-by-one.", 0),
          ("Adapter ma zachować semantykę. Wysyła 0 jako 0 i nie powinien zmieniać numeru.", 0)],
    251: [(None, 1),
          ("Konwersja na sesję nie jest konwersją na osobę: ci sami użytkownicy wracali częściej. "
           "Sprawdź konwersję na unikalnego użytkownika i średnią wartość zamówienia, bo sam odsetek nie mierzy przychodu.", 1),
          ("Mianownikiem są sesje, a jedna osoba może generować wiele wejść. "
           "Porównaj liczbę kupujących wśród unikalnych użytkowników i przychód na użytkownika.", 1),
          ("Jedna osoba może mieć wiele sesji, więc konwersja na sesję nie oznacza konwersji na osobę.", 1/2),
          ("Trzy razy więcej sesji oznacza trzy razy więcej unikalnych użytkowników.", 0),
          ("Sesje, mianownik, unikalni, te same osoby, przychód, CAC, ROAS.", 0),
          ("Wyższa konwersja sesji gwarantuje wyższy przychód i uzasadnia zwiększenie budżetu.", 0)],
    253: [(None, 1),
          ("Siła na długim ramieniu to F/10, a jej droga to 10h. Praca Fh jest taka sama bez tarcia, "
           "więc zysk na sile wymaga większej drogi.", 1),
          ("Dla ciężaru 1000 N potrzeba 100 N; gdy ciężar idzie o 1 cm, ręka idzie o 10 cm. "
           "W idealnym przypadku wykonuje się tyle samo pracy, ale mniejszą siłą.", 1),
          ("Siła 10 razy mniejsza, droga 10 razy większa, praca zmniejsza się 10 razy.", 1/2),
          ("Siła 10 razy większa, droga 10 razy mniejsza, praca zmniejsza się 10 razy.", 0),
          ("Dźwignia, 10 razy, dłuższa, złota reguła, równa.", 0),
          ("Praca jest mniejsza, ponieważ droga i siła są mniejsze.", 0)],
    254: [(None, 1),
          ("Izolowane punkty mogą być błędami pomiaru, a seria kolejnych wysokich odczytów sugeruje zmianę poziomu. "
           "Zachowaj i zbadaj odcinek, bo usunięcie go może ukryć awarię lub zmianę procesu.", 1),
          ("Kolejność ma znaczenie: rozproszone odchylenia mogą być szumem, zgrupowane wskazują możliwą zmianę reżimu. "
           "Oznacz serię i sprawdź jej przyczynę, zamiast usuwać ją tym samym filtrem.", 1),
          ("Pojedyncze punkty mogą być szumem, a 20 pod rząd może oznaczać zmianę poziomu.", 1/2),
          ("Seria to na pewno szum, należy ją usunąć bez badania.", 0),
          ("Szum, trwały poziom, kontekst, zachować, kalibracja.", 0),
          ("Liczebności są równe, więc należy potraktować obie grupy identycznie.", 0)],
    255: [(None, 1),
          ("Masa jest miarą bezwładności w kg; ciężar jest siłą w N. "
           "Na Księżycu masa się nie zmienia, a ciężar jest mniejszy. "
           "W potocznym ważeniu mówi się o ciężarze, chociaż waga pokazuje kilogramy.", 1),
          ("Masa w kilogramach pozostaje taka sama na Księżycu, lecz siła ciężkości w niutonach maleje około sześć razy. "
           "W mowie codziennej podajemy masę, mówiąc ile ktoś waży.", 1),
          ("Masę mierzy się w kg, ciężar w N.", 1/3),
          ("Masa jest siłą w N, ciężar mierzy się w kg. Na Księżycu masa maleje, ciężar jest taki sam.", 0),
          ("Kilogram, niuton, taka sama, 1/6, jednostka siły.", 0),
          ("Na Księżycu masa i ciężar są niezmienne.", 0)],
    256: [(None, 1),
          ("to schodki :n :bok\nif :n = 0 [stop]\nforward :bok\nleft 90\nschodki :n - 1 :bok + 5\nend\nschodki 6 10", 1),
          ("```logo\nto schodki :n :bok\nif :n > 0 [fd :bok rt 90 schodki :n - 1 :bok + 2]\nend\nschodki 6 7\n```", 1),
          ("to schodki :n :bok\nif :n > 0 [fd :bok rt 90 schodki :n - 1 :bok + 0]\nend\nschodki 6 60", 0),
          ("to schodki :n :bok\nif :n > 0 [fd :bok rt 90 schodki :n - 2 :bok - 1]\nend\nschodki 6 60", 0),
          ("to schodki :n :bok\nif :n > 0 [rt 90 schodki :n - 1 :bok - 1 fd :bok]\nend\nschodki 6 60", 0),
          ("to schodki :n :bok\nif :n > 0 [fd :bok rt 90 schodki :n - 1 :bok + 1]\nend\nschodki 5 60", 0)],
    258: [(None, 1),
          ("**proj_a(b) = [7/9, 14/9, 14/9]**", 1),
          ("Rzut: [0.778; 1.556; 1.556].", 1),
          ("proj_a(b) = [7/9, 14/9, 14/9] lub [1, 2, 2].", 0),
          ("proj_a(b) = [7/9, 14/9, 14/9]\nWynik: [1, 2, 2].", 0),
          ("proj_b(a) = [7/9, 14/9, 14/9]", 0),
          ("proj_a(b) = [-7/9, 14/9, 14/9]", 0)],
    259: [(None, 1),
          ("Według ciągłości historii wybieram pierwszy statek: naprawiano go bez przerwy.", 1),
          ("Według kryterium materiału tym samym statkiem jest drugi, złożony z oryginalnych desek.", 1),
          ("Według funkcji nie da się rozstrzygnąć, bo nie wiemy, czy oba pełnią tę samą funkcję.", 1),
          ("Według materiału wygrywa pierwszy statek po wymianie desek.", 0),
          ("Według ciągłości to drugi, złożony później z odłożonych desek.", 0),
          ("Pierwszy lub drugi. Ciągłość, materiał, funkcja.", 0),
          ("Nie ma jednej odpowiedzi; nie określam kryterium.", 0)],
    260: [(None, 1),
          ("Nie ma uniwersalnego zwycięzcy: 3B Q8 może być szybszy, ale większy 7B Q4 może mieć lepszą jakość zależnie od modelu i zadania. "
           "Na docelowym CPU porównaj tok/s i jakość na reprezentatywnych próbach.", 1),
          ("Bez nazw i zastosowania nie da się wybrać: wyższa precyzja 3B nie gwarantuje jakości, a 7B może działać wolniej. "
           "Zmierz czas oraz poprawność obu modeli na swoich zadaniach.", 1),
          ("Bez znajomości modeli nie da się wskazać zwycięzcy.", 1/3),
          ("7B Q4 zawsze wygrywa szybkością i jakością, nie ma sensu nic mierzyć.", 0),
          ("3B Q8 i 7B Q4: CPU, jakość, szybkość, kompromis, benchmark.", 0),
          ("Każdy 3B Q8 jest lepszy od 7B Q4, bo Q8 oznacza więcej bitów.", 0)],
    263: [(None, 1),
          ("Mnożenie daje szansę wspólnego zajścia konkretnych niezależnych zdarzeń. "
           "Rozkład sumy to splot stu gęstości jednostajnych.", 1),
          ("Jedna suma może powstać z wielu kombinacji; iloczyn dotyczy tylko wspólnego zdarzenia. "
           "Dla stu składników można przybliżyć sumę rozkładem normalnym z CTG.", 1),
          ("Rozkład sumy oblicz przez splot gęstości.", 1/2),
          ("Rozkład sumy to iloczyn prawdopodobieństw, bo zmienne są niezależne.", 0),
          ("Suma, spójnik, splot, rozkład normalny, średnia, wariancja.", 0),
          ("Dodaj prawdopodobieństwa składników i otrzymasz prawdopodobieństwo sumy.", 0)],
    265: [(None, 1),
          ("Setter mutuje wspólny stan, więc ustawienie z jednej operacji może przeciec do innej. "
           "Dobieraj strategię na każde wywołanie na podstawie danych wejściowych, np. przez selektor.", 1),
          ("Niech metoda wybiera algorytm według swoich argumentów, a nie konfiguracji konstruktora. "
           "Setter rozproszyłby regułę po wywołujących i uzależniał wynik od kolejności wywołań.", 1),
          ("Wybieraj algorytm na podstawie danych każdego wywołania.", 1/2),
          ("Publiczny setter, mutowalność, wątki, DI, wybór, kontekst.", 0),
          ("Setter rozwiąże problem: ustaw globalnie algorytm przed każdym wywołaniem.", 0),
          ("Ustaw zawsze tę samą strategię w konstruktorze i ignoruj dane wejściowe.", 0)],
    266: [(None, 1),
          ("To efekt niezależnych zaokrągleń, nie błąd danych. Pokaż więcej miejsc po przecinku lub dodaj adnotację o zaokrągleniu.", 1),
          ("Suma dokładnych udziałów to 100%, ale ich niezależne zaokrąglenie może dać 99% lub 101%. "
           "Gdy suma musi wynosić 100%, zaokrąglij w dół i dodaj punkty największym resztom.", 1),
          ("Niezależne zaokrąglenia wyjaśniają różnicę.", 1/2),
          ("To błąd raportu: udziały po zaokrągleniu zawsze muszą dać 100%.", 0),
          ("Zaokrąglenie, poprawne, reszta, 100%.", 0),
          ("Usuń kanał ze skrajną wartością, żeby suma się zgadzała.", 0)],
    269: [(None, 1),
          ("B ma obciążoną próbę z jednej dzielnicy, więc nie reprezentuje miasta. "
           "Porównanie samych średnich pomija zmienność i niepewność. Przydałyby się mediana i kwartyle.", 1),
          ("Dobór próby B nie jest reprezentatywny. "
           "Nie uwzględniono różnej precyzji oszacowań przy tych liczebnościach; potrzebny jest rozrzut, np. odchylenie standardowe.", 1),
          ("Próba z jednej dzielnicy nie reprezentuje miasta; brakuje mediany i percentyli.", 2/3),
          ("Próby są porównywalne, a większa średnia zawsze rozstrzyga.", 0),
          ("Dobór, segment, agregacja, kwartyl, ogon rozkładu.", 0),
          ("Wiemy wszystko, bo znamy obie średnie i liczebności.", 0)],
    270: [(None, 1),
          ("Około 1,2 g: gęstość wynosi 1,2 kg/m³, a 1 l = 0,001 m³.", 1),
          ("Około jednego grama. Metr sześcienny powietrza ma masę około kilograma i mieści tysiąc litrów.", 1),
          ("Około 1,2 g.", 1/2),
          ("Około 1,2 kg, bo gęstość to 1,2 kg/m³, a litr to tysięczna część metra sześciennego.", 1/2),
          ("1,2, gęstość, dm³, woda, tysiąc.", 0),
          ("Powietrze nic nie waży, bo jest gazem.", 0)],
    271: [(None, 1),
          ("```logo\nto prostokat :a :b\nrepeat 2 [fd :a lt 90 fd :b lt 90]\nend\n```", 1),
          ("to prostokat :a :b\nfd :a rt 90 fd :b rt 90 fd :a rt 90 fd :b\nend", 1),
          ("to prostokat :a :b\nrepeat 2 [fd :a rt 90 fd :b rt 90]\nfd 1\nend", 0),
          ("to prostokat :a :b\nrepeat 2 [fd :a rt 90 fd :b rt 90]\npu setxy 20 20\nend", 0),
          ("to prostokat :a :b\nrepeat 2 [fd :a rt 45 fd :b rt 135]\nend", 0),
          ("to prostokat :a :b\nrepeat 2 [fd 120 rt 90 fd 60 rt 90]\nend", 0)],
    273: [(None, 1),
          ("Zostaw u1=v1, od drugiego wektora odejmij jego rzut na pierwszy. "
           "Usuwasz składową równoległą, więc reszta jest prostopadła.", 1),
          ("Gram–Schmidt: zachowaj pierwszy wektor, a drugi zastąp różnicą v2 − proj_u1(v2). "
           "Iloczyn skalarny reszty z u1 jest zerowy.", 1),
          ("Od drugiego wektora odejmij jego rzut na pierwszy, który pozostaw bez zmian.", 1/2),
          ("Dodaj rzut drugiego wektora na pierwszy, żeby uzyskać prostopadłość.", 0),
          ("Gram, Schmidt, rzut, składowa, prostopadły, niezależny.", 0),
          ("Odejmij rzut pierwszego wektora od pierwszego. Zero utworzy bazę.", 0)],
    275: [(None, 1),
          ("Model przewiduje prawdopodobne tokeny zamiast weryfikować fakty. "
           "1) Pobieraj źródła przez RAG. 2) Sprawdzaj twierdzenia w bazie faktów. "
           "3) Wymagaj odpowiedzi „nie wiem”, gdy brak dowodów.", 1),
          ("Generowanie następnych tokenów może tworzyć wiarygodne zdania bez oparcia w danych. "
           "Podaj modelowi wiarygodne źródła, ogranicz temperaturę i zweryfikuj wynik niezależnym narzędziem.", 1),
          ("Model przewiduje kolejne tokeny, nie weryfikując informacji.", 1/4),
          ("Mechanizm: temperatura. RAG, temperatura, walidacja.", 0),
          ("Model weryfikuje wszystkie fakty i nigdy nie zmyśla.", 0),
          ("Zwiększ temperaturę, usuń źródła i wyłącz weryfikację.", 0)],
    278: [(None, 1),
          ("Wariancja sumy to 13 + 12ρ. Dla ρ = −1 jest 1, dla ρ = 1 jest 25; "
           "13 jest tylko dla zerowej korelacji. Im niższa korelacja, tym mniejsze ryzyko portfela.", 1),
          ("Kolega ma rację: od sumy wariancji trzeba odjąć lub dodać składnik kowariancji. "
           "Przy korelacji -1 otrzymujemy 1, przy +1 otrzymujemy 25, a przy zerowej kowariancji 13. "
           "Dywersyfikacja przy niższej korelacji zmniejsza ryzyko.", 1),
          ("Wariancja wynosi 13 tylko przy zerowej kowariancji.", 1/3),
          ("Wariancja sumy jest zawsze 13, a korelacja nie ma wpływu.", 0),
          ("13, 1, 25, kowariancja, ryzyko, dywersyfikacja.", 0),
          ("Dla ρ = 1 wariancja wynosi 1, a dla ρ = -1 wynosi 25; niższa korelacja zwiększa ryzyko.", 0)],
    280: [(None, 1),
          ("Kontekst deleguje do wymiennego algorytmu przez wspólny interfejs. "
           "Warto, gdy warianty często się zmieniają. Zamiast `if method == 'card': pay_card()` "
           "i gałęzi przelewu wywołaj `strategy.pay()`.", 1),
          ("Oddziel rodzinę algorytmów za wspólną abstrakcją, a klient niech wywołuje wybrany obiekt. "
           "Gdy rośnie switch po formacie pliku, zastąp gałęzie `csv` i `json` strategiami `export(data)`.", 1),
          ("Rodzina wymiennych algorytmów ma wspólny interfejs, a kontekst deleguje do aktualnego wariantu.", 1/3),
          ("Strategy to singleton z jedną globalną instancją.", 0),
          ("Interfejs, kontekst, if, switch, algorytm, wariant.", 0),
          ("Należy dopisywać kolejne if/else do jednej metody, żeby algorytmy były wymienne.", 0)],
    281: [(None, 1),
          ("Liczba wejść wzrosła proporcjonalnie szybciej niż zamówienia. "
           "Porównaj konwersję przed i po w tych samych segmentach źródeł ruchu, aby oddzielić efekt zmiany składu.", 1),
          ("Z 10/100 do 15/200: zamówień więcej, ale odsetek spada z 10% do 7,5%. "
           "Policz wskaźnik osobno dla porównywalnych kohort i sprawdź, czy zmienił się udział grup.", 1),
          ("Ruch wzrósł procentowo bardziej niż liczba zamówień.", 1/2),
          ("Zamówienia wzrosły szybciej niż wejścia, dlatego iloraz spadł.", 0),
          ("Mianownik, wejścia, kampania, segment, kohorta.", 0),
          ("Sprawdź jedynie liczbę zamówień — jej wzrost dowodzi, że nie ma spadku.", 0)],
    283: [(None, 1),
          ("Pomylił moc z energią. Grzejnik dostarczył 6 kWh.", 1),
          ("Zużycie: 21,6 MJ, czyli 2 kW × 3 h = 6 kWh. Kilowat mierzy moc, kilowatogodzina — energię.", 1),
          ("Pomylił moc z energią; zużycie wynosiło 7 kWh.", 1/2),
          ("Zużycie wynosi 6 kW, a kilowatogodzina jest jednostką mocy.", 0),
          ("6 kWh, moc, energia, kilowatogodzina, mnożenie.", 1/2),
          ("Pomylił moc z energią. Wynik może być 6 kWh lub 7 kWh.", 1/2)],
    285: [(None, 1),
          ("Ziemia przesuwa się na orbicie o ok. 1° dziennie, więc po pełnym obrocie względem gwiazd "
           "musi obrócić się o dodatkowy stopień, by znów skierować południk ku Słońcu. "
           "Obrót 360° trwa około 24 h, czyli 1° to około 4 minuty.", 1),
          ("Ziemia obiega Słońce w tym samym kierunku, w którym się obraca. "
           "W roku wykonuje o jeden pełny obrót więcej względem gwiazd niż jest dób słonecznych. "
           "Dzieląc 24 h przez około 366, dostajemy ok. 4 minuty różnicy.", 1),
          ("W ruchu orbitalnym Ziemia musi obrócić się dodatkowo, by Słońce wróciło na południk.", 1/2),
          ("Doba gwiazdowa jest krótsza o 3 min 56 s.", 0),
          ("Orbita, obrót, 365,24, 366,24, 3 min 56 s.", 0),
          ("Orbita skraca dobę słoneczną, bo Ziemia obraca się o mniej niż 360° do następnego południa.", 0)],
    286: [(None, 1),
          ("fd 50: przesuń żółwia do przodu o 50. rt 90: obróć w prawo o 90°. "
           "pu: unieś pióro. pd: opuść pióro.", 1),
          ("**fd 50** — naprzód 50 kroków; **rt 90** — skręt w prawo o kąt prosty; "
           "**pu** — ruch bez rysowania; **pd** — ruch z rysowaniem.", 1),
          ("fd 50: wstecz 50; rt 90: w lewo 90; pu: pióro w dół; pd: pióro w górę.", 0),
          ("fd 50: do przodu o 50; rt 90: w lewo; pu: pion; pd: pion.", 1/4),
          ("fd 50: do przodu o 50 lub wstecz; rt 90: w lewo; pu: pióro w dół; pd: pióro w górę.", 0),
          ("Do przodu, prawo, w górę, w dół.", 0)],
    287: [(None, 1),
          ("Zapisz (2,1)=α(1,1)+β(1,-1). Rozwiąż α+β=2 oraz α−β=1. Wynik: (3/2, 1/2).", 1),
          ("Ułóż macierz z nowych wektorów jako kolumnami i zastosuj jej odwrotność do (2,1). "
           "Współrzędne w nowej bazie: (1.5, 0.5).", 1),
          ("Układ: α+β=2, α−β=1.", 1/2),
          ("Przemnóż przez macierz bazy zamiast odwrotnej. Wynik: (1/2, 3/2).", 0),
          ("Układ: α+β=2, α−β=1. Wynik: (1/2, 3/2).", 1/2),
          ("Macierz odwrotna, układ równań, α, β, 1/2, 3/2.", 0)],
}


_REMAINING_KEYS = {
    239: "fil-h-eksperyment-myslowy", 241: "logo-u-spirala", 243: "vec-u-objętość",
    248: "prob-v-zaklad-o-oczekiwana-wartosc", 249: "bledy-u-timeout-a-states",
    250: "wzorce-h-adapter-ukrywa-semantyke", 251: "dane-u-wskaznik-na-osobach-a-sesje",
    253: "fiz-u-dzwignia-i-praca", 254: "anom-h-skoki-poziomu-a-pojedyncze-szczyty",
    255: "wiedza-v-fizykа-podstawy", 256: "logo-v-dwiesciezny-prostokat",
    258: "vec-rzut", 259: "fil-h-identycznosc", 260: "llm-rozmiar-vs-jakosc",
    263: "prob-u-rozklad-sumy", 265: "wzorce-u-strategia-wybrana-w-konstruktorze",
    266: "dane-v-procenty-nie-suma", 269: "blad-naleznosc-do-grupy",
    270: "wiedza-v-powietrze-litr", 271: "logo-h-prostokat-procedura",
    273: "vec-v-ortogonalizacja", 275: "llm-halucynacje", 278: "prob-v-wariancja-sumy-i-korelacja",
    280: "wzorce-strategia", 281: "dane-u-kpi-nie-monotoniczne", 283: "fiz-h-kwh-to-nie-kw",
    285: "wiedza-u-doba-gwiazdowa", 286: "logo-podstawy", 287: "vec-u-baza-zmiana",
}


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(_REMAINING_KEYS[number], answer, expected, id=f"{number}-{index}")
    for number, cases in _REMAINING_CASES.items()
    for index, (answer, expected) in enumerate(cases)
])
def test_remaining_cards(key, answer, expected):
    _check(key, answer, expected)


# Próby przeglądu: warianty i negatywy z pomiaru starego gradera (HEAD) oraz poprawki
# znalezione przy przeglądzie (granica słowa przy „czyli”, `F = Q/10`, przybliżenie rzutu).
_REVIEW_CASES = {
    'fil-h-eksperyment-myslowy': [
        ('Zasada A (konsekwencjalizm): należy minimalizować liczbę ofiar, więc przestawić zwrotnicę. Zasada B (deontologia): nie wolno poświęcić niewinnego człowieka jako środka do celu. Różnica: pierwsza ocenia skutki, druga przestrzeganie reguł niezależnie od skutków.', 1),
        ('Konflikt: maksymalizacja dobra (ratuj pięć) kontra zakaz traktowania człowieka jako narzędzia. Pierwsza teoria liczy bilans skutków, druga uznaje bezwzględne obowiązki i reguły.', 1),
        ('Utylitaryzm ma rację, trzeba przestawić zwrotnicę.', 0),
        ('Konsekwencjalizm, deontologia, Kant, Mill.', 0),
        ('Zasada A: minimalizuj liczbę ofiar. Zasada B: nie wolno poświęcać jednostki.', 1 / 2),
        ('Pierwsza zabrania przestawiać zwrotnicę, druga nakazuje.', 0),
        ('Obie teorie oceniają skutki, różnią się liczbą ofiar.', 0),
        ('Zasada 1: należy przestawić zwrotnicę, ponieważ zabijając 1 osobę, ratuje się 5. Zasada 2: nie wolno poświęcać niewinnej jednostki. Zasada 1 ocenia czyn przez skutki, zasada 2 przez zakaz traktowania osoby jako środka.', 1),
        ('Dylemat: „Wagonik jedzie na 5 osób. Możesz przestawić zwrotnicę, zabijając 1 osobę, ratując 5.” Pierwsza teoria nakazuje przestawić, druga twierdzi, że nie wolno poświęcić jednostki dla większej liczby innych.', 0),
    ],
    'logo-u-spirala': [
        ('a) 10 boków: 10, 20, 30, ..., 100.\nb) 550.\nc) 300°, figura się nie zamknie.\nd) Boki mają różne długości.', 1),
        ('a) Dziesięć odcinków o długościach od 10 do 100 co 10.\nb) Suma = 550.\nc) Obrót 300 stopni — droga pozostaje otwarta.\nd) Boki rosną, więc nie są równe.', 1),
        ('a) 10 boków: 10, 20, ..., 100.\nb) 550 lub 1000.\nc) 300°, nie zamknie się.\nd) Boki są nierówne.', 1 / 2),
        ('a) 10 boków: 10, 20, ..., 100.\nb) 500.\nc) 360°, figura się zamknie.\nd) Kąty są różne.', 0),
        ('10 20 30 100 550 300 nie zamknie rosną', 0),
        ('a) 10 boków po 10.\nb) 100.\nc) 300°.\nd) Bo to spirala.', 0),
        ('a) 10 boków: 10, 20, 30, ..., 100.\nb) 550.\nc) 300°, zamknie się.\nd) Boki mają różne długości.', 3 / 4),
        ('a) 10 boków: 10, 20, 30, ..., 100.\nb) suma = 550 czyli 10·55.\nc) 300°, nie zamknie się.\nd) Boki mają różne długości.', 1),
    ],
    'vec-u-objętość': [
        ('a) 15\nb) 15\nc) Nie, iloczyn mieszany ≠ 0, więc są liniowo niezależne.\nd) Znak zmieni się na przeciwny: −15.', 1),
        ('a) (a×b)·c = (−3, 6, −3)·(0, 3, 1) = 15.\nb) V = |15| = 15.\nc) Nie są współpłaszczyznowe, bo wyznacznik jest różny od zera.\nd) Wynik zmieni znak: −15.', 1),
        ('a) −15\nb) 15\nc) Nie, wyznacznik niezerowy.\nd) 15.', 1 / 2),
        ('a) 15\nb) −15\nc) Tak, są współpłaszczyznowe.\nd) Znak bez zmian.', 1 / 4),
        ('a) 15 lub 13\nb) 15\nc) Nie, iloczyn różny od zera.\nd) −15.', 3 / 4),
        ('iloczyn mieszany 15 objętość 15 niezależne -15', 0),
        ('a) 15\nb) 15\nc) Nie.\nd) −15.', 3 / 4),
    ],
    'prob-v-zaklad-o-oczekiwana-wartosc': [
        ('Wartość oczekiwana jest nieskończona, bo każdy składnik szeregu 2^n·(1/2)^n jest równy 1, a szereg jest rozbieżny. Rozwiązanie: użyteczność pieniędzy rośnie wolniej (logarytm Bernoulliego), a kasyno ma ograniczony kapitał, więc nie wypłaci dużych kwot.', 1),
        ('To paradoks petersburski: średnia wypłata jest nieskończona, bo rzadkie ogromne wygrane wnoszą po 1 zł każda. Ludzie mają awersję do ryzyka, a realny limit wypłat ucina ogon.', 1),
        ('Średnia wynosi 2 zł, więc gra jest tania.', 0),
        ('Paradoks petersburski, użyteczność, logarytm.', 0),
        ('Wartość oczekiwana jest nieskończona, bo szereg jest rozbieżny. Nie wiadomo, co to rozwiązuje.', 0),
        ('Ludzie mają awersję do ryzyka i nie lubią hazardu.', 1 / 2),
        ('Wartość oczekiwana jest skończona i wynosi 4 zł; awersja do ryzyka tłumaczy resztę.', 1 / 2),
        ('Wartość oczekiwana jest nieskończona, bo szereg jest rozbieżny: każdy składnik 2^n·2^(−n) = 1. Rozwiązanie: logarytmiczna funkcja użyteczności (Bernoulli) daje skończoną wartość.', 1),
        ('W grze rzucasz monetą do pierwszego orła; jeśli wypadnie w n-tym rzucie, wygrywasz 2^n złotych. Wartość oczekiwana jest nieskończona, a mimo to nikt nie zapłaci za tę grę dużo.', 0),
        ('Wartość oczekiwana jest nieskończona, bo suma 2^n·(1/2)^n po wszystkich n się nie zatrzymuje. Ludzie mają awersję do ryzyka.', 1),
        ('Wartość oczekiwana jest nieskończona, bo wygrana 2^n rośnie. Ludzie mają awersję do ryzyka.', 1 / 2),
        ('Wartość oczekiwana jest nieskończona: \\[ E = \\sum_{n=1}^{\\infty} 2^n \\cdot \\frac{1}{2^n} = \\sum_{1}^{\\infty} 1 = \\infty \\]. Dodatkowe złote mają malejącą użyteczność.', 1),
    ],
    'bledy-u-timeout-a-states': [
        ('Timeout nie oznacza niepowodzenia: serwer mógł wykonać operację. Klient powinien odpytać o status operacji po jej identyfikatorze albo ponowić żądanie z kluczem idempotencji.', 1),
        ('Brak odpowiedzi nie dowodzi porażki — wynik jest nieznany. Najpierw sprawdź stan zasobu na serwerze, potem zdecyduj o ponowieniu.', 1),
        ('Ponawiaj bez zabezpieczeń, aż się uda.', 0),
        ('Timeout to błąd, więc automatycznie cofnij operację.', 0),
        ('idempotencja status timeout', 0),
        ('Zwiększ limit czasu klienta.', 0),
        ('Timeout nie oznacza niepowodzenia, bo serwer mógł zakończyć operację.', 1 / 2),
    ],
    'wzorce-h-adapter-ukrywa-semantyke': [
        ('Adapter miał przetłumaczyć semantykę, nie tylko nazwy: strony od 0 trzeba zamienić na strony od 1, czyli page = offset + 1.', 1),
        ('Złamany obowiązek konwersji: adapter powinien mapować numerację od zera na numerację od jedynki (offset 0 trafia na stronę 1).', 1),
        ('Adapter powinien ustawić page = offset - 1.', 0),
        ('Złamano zasadę pojedynczej odpowiedzialności.', 0),
        ('Adapter, offset, page, semantyka.', 0),
        ('Testy jednostkowe były złe; trzeba dodać testy integracyjne.', 0),
        ('Adapter nie powinien zmieniać numeru strony, tylko go przekazać.', 0),
    ],
    'dane-u-wskaznik-na-osobach-a-sesje': [
        ('Te same osoby generują wiele sesji, więc konwersja na sesję nie mówi o liczbie klientów. Trzeba mierzyć zamówienia na unikalnego użytkownika i przychód.', 1),
        ('Przeoczono mianownik: użytkownicy wracali wielokrotnie, sesji przybyło, a ludzi nie. Należy porównać konwersję na użytkownika i koszt pozyskania klienta.', 1),
        ('Kampania była zła.', 0),
        ('sesje użytkownicy konwersja przychód', 0),
        ('Te same osoby generują wiele sesji.', 1 / 2),
        ('Trzeba mierzyć przychód i wartość zamówienia.', 1 / 2),
        ('Konwersja wzrosła, więc wszystko jest dobrze; spadek przychodu to sezonowość.', 0),
    ],
    'fiz-u-dzwignia-i-praca': [
        ('Siła jest 10 razy mniejsza niż ciężar, ale droga punktu siły jest 10 razy większa. Praca W = F·s pozostaje taka sama. Dźwignia daje zysk na sile kosztem drogi, nie zmniejsza pracy.', 1),
        ('F = Q/10, droga 10h, praca = Q/10 · 10h = Qh — tyle samo pracy. Dźwignia nie zmniejsza pracy, zmienia tylko siłę i drogę.', 1),
        ('Siła jest 10 razy mniejsza, więc praca też jest 10 razy mniejsza — student ma rację.', 1 / 4),
        ('Siła 10 razy mniejsza, droga 10 razy większa.', 1 / 2),
        ('Dźwignia nie zmienia pracy.', 1 / 4),
        ('siła droga praca dźwignia 10', 0),
        ('Siła jest 10 razy większa, a droga 10 razy mniejsza; praca taka sama.', 1 / 4),
        ('F = 0,1Q, droga s = 10h, praca W = F·s = Qh — taka sama jak bez dźwigni.', 1),
    ],
    'anom-h-skoki-poziomu-a-pojedyncze-szczyty': [
        ('Pojedyncze rozproszone punkty to zwykle szum lub błąd pomiaru, ale seria 20 punktów pod rząd oznacza zmianę poziomu (np. awarię). Serię trzeba zachować i zbadać przyczynę, a nie usuwać.', 1),
        ('Izolowane odczyty to artefakty, a 20 kolejnych wysokich odczytów to przesunięcie poziomu. Usunięcie ich może ukryć awarię czujnika.', 1),
        ('Wszystkie wartości odstające należy usunąć tym samym filtrem.', 0),
        ('szum seria przesunięcie awaria', 0),
        ('Pojedyncze punkty to szum.', 0),
        ('Seria 20 punktów pod rząd to zmiana poziomu.', 0),
        ('Trzeba użyć mediany zamiast średniej.', 0),
    ],
    'wiedza-v-fizykа-podstawy': [
        ('Masa to ilość materii w kg, ciężar to siła w niutonach (N). Na Księżycu masa się nie zmienia, a ciężar maleje około 6 razy. Mylimy je, bo potocznie mówimy „ważę 70 kg”.', 1),
        ('Masa [kg] jest stała; ciężar Q = m·g [N] zależy od grawitacji. Na Księżycu masa taka sama, ciężar ok. 1/6. Potocznie mówimy, że ważymy kilogramy.', 1),
        ('Masa i ciężar to to samo, oba w kg.', 0),
        ('Na Księżycu masa maleje 6 razy.', 0),
        ('masa ciężar kg N Księżyc', 1 / 3),
        ('Masa to ilość materii w kg, ciężar to siła w niutonach.', 1 / 3),
        ('Masa w kg, ciężar w N. Na Księżycu masa się nie zmienia, ciężar jest mniejszy.', 2 / 3),
    ],
    'logo-v-dwiesciezny-prostokat': [
        ('```logo\nto schodki :n :bok\n  if :n > 0 [fd :bok rt 90 schodki :n - 1 :bok + 10]\nend\n\nschodki 6 10\n```', 1),
        ('```logo\nto schodki :n :bok\n  if :n = 0 [stop]\n  fd :bok\n  rt 90\n  schodki :n - 1 :bok - 5\nend\n\nschodki 6 40\n```', 1),
        ('```logo\nto schodki :n :bok\n  if :n > 0 [fd :bok rt 90 schodki :n - 1 :bok]\nend\n\nschodki 6 50\n```', 0),
        ('```logo\nto schodki :n :bok\n  repeat :n [fd :bok rt 90]\nend\n\nschodki 6 50\n```', 0),
        ('```logo\nto schodki :n :bok\n  if :n > 0 [fd :bok rt 90 schodki :n - 1 :bok + 10]\nend\n\nschodki 4 10\n```', 0),
        ('```logo\nto schodki :n :bok\n  fd :bok rt 90 schodki :n - 1 :bok + 10\nend\n\nschodki 6 10\n```', 0),
        ('```logo\nto schodki :n :bok\n  if :n > 0 [fd :bok rt 60 schodki :n - 1 :bok + 10]\nend\n\nschodki 6 10\n```', 0),
    ],
    'vec-rzut': [
        ('proj_a(b) = [7/9, 14/9, 14/9]', 1),
        ('b·a = 7, |a|² = 9, więc proj_a(b) = (7/9)·[1, 2, 2] = [0,778; 1,556; 1,556]', 1),
        ('proj_a(b) = [7/9, 14/9, 14/9] lub [7/3, 14/3, 14/3]', 0),
        ('proj_a(b) = [21/11, 7/11, 7/11]', 0),
        ('proj_a(b) = [7, 14, 14]', 0),
        ('proj_a(b) = [0,7, 1,5, 1,5]', 0),
        ('proj_a(b) = 7/9', 0),
        ('proj_a(b) = [7/9, 14/9, 14/9], czyli ok. [0,78; 1,56; 1,56]', 1),
    ],
    'fil-h-identycznosc': [
        ('Przyjmuję kryterium ciągłości: tym samym statkiem jest pierwszy, stopniowo naprawiany.', 1),
        ('Według kryterium materiału tym samym statkiem jest drugi, złożony z oryginalnych desek.', 1),
        ('Według kryterium ciągłości tym samym jest drugi statek.', 0),
        ('Tym samym jest pierwszy lub drugi.', 0),
        ('Według materiału tym samym statkiem jest pierwszy.', 0),
        ('ciągłość materiał funkcja', 0),
        ('Kryterium funkcji: nie da się rozstrzygnąć bez dodatkowych informacji o funkcji statków.', 1),
    ],
    'llm-rozmiar-vs-jakosc': [
        ('Nie da się wskazać jednoznacznego zwycięzcy bez konkretnych modeli i zadań. 7B Q4 bywa lepszy jakościowo, ale wolniejszy, a 3B Q8 szybszy. Trzeba zmierzyć jakość i tok/s na docelowym CPU w swoich zadaniach.', 1),
        ('Zależy od zadania i modelu. Większy model jest zwykle wolniejszy, mniejszy szybszy, a jakość bywa różna; przetestuj oba na reprezentatywnych zadaniach i porównaj czas odpowiedzi.', 1),
        ('7B Q4 zawsze wygrywa.', 0),
        ('Nie da się wskazać zwycięzcy.', 1 / 3),
        ('3B Q8 jest szybszy, 7B Q4 daje lepszą jakość.', 1 / 3),
        ('Trzeba przetestować oba modele na swoich zadaniach.', 0),
        ('kwantyzacja jakość prędkość benchmark', 0),
    ],
    'prob-u-rozklad-sumy': [
        ('Mnożenie prawdopodobieństw daje prawdopodobieństwo wspólnego zajścia niezależnych zdarzeń, a nie rozkład sumy. Rozkład sumy to splot gęstości; dla 100 składników można użyć przybliżenia normalnego (CTG).', 1),
        ('Iloczyn opisuje jedną konkretną kombinację wartości. Poprawnie: rozkład sumy wyznacza się splotem rozkładów, a w praktyce przybliża rozkładem normalnym z twierdzenia granicznego.', 1),
        ('Należy dodać prawdopodobieństwa składowych.', 0),
        ('splot CTG normalny', 1 / 2),
        ('Mnożenie daje prawdopodobieństwo wspólnego zajścia zdarzeń, a nie rozkład sumy.', 1 / 2),
        ('Trzeba użyć przybliżenia normalnego.', 1 / 2),
        ('Mnożenie jest poprawne, bo składowe są niezależne.', 0),
    ],
    'wzorce-u-strategia-wybrana-w-konstruktorze': [
        ('Setter mutuje współdzielony obiekt i przenosi decyzję do wołającego. Wybór strategii powinien zależeć od danych wejściowych przy każdym wywołaniu: metoda dobiera strategię na podstawie argumentów.', 1),
        ('Wybór algorytmu zależy od danych wejściowych, więc należy go dokonywać przy wywołaniu (np. selektor strategii po parametrach wywołania). Setter wprowadza wspólny stan zmieniany w czasie i zależność od kolejności wywołań.', 1),
        ('Setter rozwiąże problem, wystarczy go dodać.', 0),
        ('Strategia, setter, konstruktor.', 0),
        ('Wybór strategii powinien zależeć od danych wejściowych każdego wywołania.', 1 / 2),
        ('Setter mutuje obiekt i tworzy wspólny stan.', 1 / 2),
        ('Należy użyć singletona.', 0),
    ],
    'dane-v-procenty-nie-suma': [
        ('To nie błąd, tylko skutek zaokrąglania każdego udziału osobno. Rozwiązanie: metoda największych reszt albo podanie wartości z większą liczbą miejsc po przecinku.', 1),
        ('Suma 99% lub 101% wynika z niezależnego zaokrąglenia czterech udziałów. Zaokrąglij w dół i rozdziel brakujące punkty kanałom z największą resztą.', 1),
        ('To błąd raportu, trzeba poprawić dane.', 0),
        ('zaokrąglenie 99 101', 1 / 2),
        ('To skutek zaokrąglania każdego udziału osobno.', 1 / 2),
        ('Użyj metody największych reszt.', 1 / 2),
        ('Usuń kanał o najmniejszym udziale.', 0),
    ],
    'blad-naleznosc-do-grupy': [
        ('1) Błąd doboru: 200 osób z bogatej dzielnicy to niereprezentatywna próba miasta B. 2) Porównanie samych średnich pomija rozrzut i niepewność. Brakuje mediany, kwartyli i odchylenia standardowego.', 1),
        ('Próba B jest obciążona, a średnia nie mówi nic o rozkładzie; potrzebne są percentyle i histogram czasów dojazdu.', 1),
        ('Błędem jest to, że 35 > 25.', 0),
        ('dobór średnia mediana', 0),
        ('Próba B nie jest reprezentatywna.', 1 / 3),
        ('Brakuje mediany i odchylenia standardowego.', 1 / 3),
        ('Wszystko jest poprawne, miasto B jest gorsze.', 0),
    ],
    'wiedza-v-powietrze-litr': [
        ('Około 1,2 g. Gęstość powietrza to ok. 1,2 kg/m³, a litr to 0,001 m³, więc 1,2 kg · 0,001 = 1,2 g.', 1),
        ('Litr powietrza waży około 1,2 grama, bo metr sześcienny powietrza ma około 1,2 kilograma, a litr to tysięczna część metra sześciennego.', 1),
        ('Około 1,2 kg.', 0),
        ('Około 12 g, bo gęstość to 1,2 kg/m³.', 0),
        ('Około 1,2 g.', 1 / 2),
        ('Litr powietrza nic nie waży.', 0),
        ('Gęstość 1,2 kg/m³, litr to 0,001 m³.', 1 / 2),
    ],
    'logo-h-prostokat-procedura': [
        ('```logo\nto prostokat :a :b\n  fd :a rt 90 fd :b rt 90 fd :a rt 90 fd :b rt 90\nend\n```', 1),
        ('```logo\nto prostokat :a :b\n  repeat 2 [fd :a lt 90 fd :b lt 90]\nend\n```', 1),
        ('```logo\nto prostokat :a :b\n  repeat 2 [fd :a rt 90 fd :b rt 90]\nend\n\nprostokat 100 50\n```', 1),
        ('```logo\nto prostokat :a :b\n  repeat 4 [fd :a rt 90]\nend\n```', 0),
        ('```logo\nto prostokat :a :b\n  fd :a rt 90 fd :b rt 90 fd :a rt 90\nend\n```', 0),
        ('```logo\nto prostokat :a :b\n  repeat 2 [fd :a rt 90 fd :b rt 90]\n  fd 10\nend\n```', 0),
        ('```logo\nto prostokat :a :b\n  repeat 2 [fd :a rt 60 fd :b rt 120]\nend\n```', 0),
    ],
    'vec-v-ortogonalizacja': [
        ('Gram-Schmidt: u1 = v1, u2 = v2 − proj_u1(v2). Odejmujemy rzut, bo usuwa składową równoległą do u1 i zostaje część prostopadła.', 1),
        ('Od drugiego wektora odejmujemy jego rzut na pierwszy; wtedy iloczyn skalarny u1·u2 = 0, więc są ortogonalne.', 1),
        ('Dodajemy rzut drugiego wektora do pierwszego.', 0),
        ('Gram-Schmidt, rzut, ortogonalny.', 0),
        ('Od drugiego wektora odejmujemy jego rzut na pierwszy.', 1 / 2),
        ('Normalizujemy oba wektory do długości 1.', 0),
        ('Bierzemy iloczyn wektorowy.', 0),
    ],
    'llm-halucynacje': [
        ('Model generuje najbardziej prawdopodobne tokeny i nie sprawdza faktów. Sposoby: RAG z cytowaniem źródeł, niższa temperatura, walidacja odpowiedzi.', 1),
        ('LLM przewiduje kolejne tokeny statystycznie, bez oparcia w weryfikacji faktów. 1) Dostarcz kontekst z bazy wiedzy (RAG). 2) Obniż temperaturę. 3) Wymagaj odpowiedzi „nie wiem” przy braku danych.', 1),
        ('Halucynacje to błędy. Trzeba ich unikać.', 0),
        ('Model generuje najbardziej prawdopodobne tokeny i nie sprawdza faktów.', 1 / 4),
        ('Model zgaduje. Sposoby: RAG, temperatura, walidacja.', 0),
        ('Model generuje prawdopodobne tokeny bez weryfikacji faktów. Sposoby: obniż temperaturę, zmniejsz temperaturę, ogranicz temperaturę.', 1 / 4),
        ('token RAG temperatura walidacja', 0),
    ],
    'prob-v-wariancja-sumy-i-korelacja': [
        ('Rację ma kolega: Var(X+Y) = 13 + 2Cov = 13 + 12ρ. Wariancja 13 tylko przy zerowej kowariancji. Dla ρ = −1 wynosi 1, dla ρ = 1 wynosi 25. Niższa korelacja obniża ryzyko portfela.', 1),
        ('Var(X+Y) = 4 + 9 + 2Cov(X,Y). 13 jest tylko przy zerowej korelacji. Zakres: od 1 do 25. Dywersyfikacja: ujemna korelacja zmniejsza ryzyko.', 1),
        ('Student ma rację, wariancja zawsze wynosi 13.', 0),
        ('Kolega ma rację, zakres od 0 do 25.', 0),
        ('kowariancja korelacja 1 25 13', 0),
        ('Rację ma kolega: dla ρ = −1 wynosi 1, dla ρ = 1 wynosi 25.', 1 / 3),
        ('Var(X+Y) = 13 tylko przy zerowej kowariancji.', 1 / 3),
        ('Przy korelacji −1: Var(X+Y) = (3 − 2)^2 = 1. Przy korelacji +1: Var(X+Y) = (2 + 3)^2 = 25.', 1 / 3),
        ('Przy korelacji −1: Var(X+Y) = 13 − 12 = 1. Przy korelacji +1: Var(X+Y) = 13.', 0),
    ],
    'wzorce-strategia': [
        ('Strategy: kontekst deleguje algorytm do obiektu ze wspólnym interfejsem. Warto, gdy wariantów przybywa i switch rośnie. Przykład: zamiast `switch (format) { case CSV: ...; case JSON: ... }` wywołujemy `strategy.export(data)`.', 1),
        ('Rodzina algorytmów za wspólnym interfejsem; klient wywołuje wspólny interfejs. Używaj zamiast if/else, gdy kolejne warianty się zmieniają. Zastępowany kod: `if (type == "card") payCard(); else if (type == "przelew") payTransfer();`.', 1),
        ('Strategy to wzorzec kreacyjny tworzący obiekty.', 0),
        ('Strategy zastępuje if/else.', 0),
        ('interfejs strategia switch', 0),
        ('Wspólny interfejs, kontekst deleguje do wybranej strategii. Warto, gdy jest dużo wariantów.', 2 / 3),
        ('Strategy: wspólny interfejs i delegowanie. Przykład: switch po formacie CSV.', 1 / 3),
    ],
    'dane-u-kpi-nie-monotoniczne': [
        ('Liczba wejść wzrosła szybciej niż liczba zamówień, więc iloraz spadł. Sprawdź konwersję osobno w segmentach (źródło ruchu, urządzenie) i kohortach.', 1),
        ('Mianownik rośnie proporcjonalnie szybciej niż licznik. Żeby sprawdzić, rozbij wskaźnik na grupy według źródła ruchu i porównaj.', 1),
        ('To błąd w danych.', 0),
        ('iloraz segmenty kohorty', 0),
        ('Wejścia rosną szybciej niż zamówienia.', 1 / 2),
        ('Porównaj konwersję w segmentach.', 1 / 2),
        ('Zamówienia wzrosły, więc konwersja nie mogła spaść.', 0),
        # F0141: historyczna referencja z odwróconym kierunkiem ilorazu (strażnik z `integracja_review`).
        ('Wskaźnik to iloraz, więc rośnie także wtedy, gdy rośnie MIANOWNIK przy słabszym wzroście licznika. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY i policzyć go w każdej grupie osobno.', 1 / 2),
    ],
    'fiz-h-kwh-to-nie-kw': [
        ('Pomylił moc z energią. Kilowat to jednostka mocy. Energia: 2 kW × 3 h = 6 kWh.', 1),
        ('kW mierzy moc, a energia to moc razy czas: 6 kWh (21,6 MJ).', 1),
        ('Zużył 6 kW, wszystko się zgadza.', 0),
        ('Zużył 7 kWh, pomylił moc z energią.', 1 / 2),
        ('6 kWh lub 6 kW.', 0),
        ('Zużył 6 kWh.', 1 / 2),
        ('Pomylił moc z energią.', 1 / 2),
    ],
    'wiedza-u-doba-gwiazdowa': [
        ('Ziemia w ciągu doby przesuwa się po orbicie wokół Słońca o ok. 1°, więc musi obrócić się o ten dodatkowy kawałek, żeby Słońce wróciło na południk. 1° obrotu to 4 min (24 h / 360).', 1),
        ('W roku Ziemia wykonuje o jeden pełny obrót więcej względem gwiazd niż dób słonecznych, bo obiega Słońce. Doba gwiazdowa to 365,24/366,24 doby słonecznej, różnica ok. 1/366 doby.', 1),
        ('Bo Ziemia obraca się szybciej w nocy.', 0),
        ('Doba gwiazdowa jest krótsza o 4 minuty.', 0),
        ('Ziemia obiega Słońce, więc musi obrócić się o dodatkowy kąt.', 1 / 2),
        ('orbita obrót 4 min', 0),
        ('Ziemia obraca się o dodatkowy kawałek.', 0),
    ],
    'logo-podstawy': [
        ('fd 50 — naprzód o 50 kroków; rt 90 — obrót w prawo o 90°; pu — podnieś pióro (bez rysowania); pd — opuść pióro (rysuje).', 1),
        ('- `fd 50`: idź do przodu 50\n- `rt 90`: skręć w prawo o 90 stopni\n- `pu`: unieś pisak\n- `pd`: opuść pisak', 1),
        ('fd 50 — do tyłu o 50; rt 90 — w lewo o 90; pu — opuść pióro; pd — podnieś pióro.', 0),
        ('fd 50 — naprzód o 50; rt 90 — w prawo o 90°.', 1 / 2),
        ('fd rt pu pd', 0),
        ('fd 50 — naprzód o 50; rt 90 — w prawo o 90°; pu — opuść pióro; pd — podnieś pióro.', 1 / 2),
        ('fd 50 — naprzód o 100; rt 90 — w prawo o 90°; pu — podnieś pióro; pd — opuść pióro.', 1 / 2),
        ('fd 50 — naprzód o 50; rt 90 — w prawo o 90°; pu — podnieś pióro, nie rysuje; pd — opuść pióro, rysuje.', 1),
        ('fd 50 — naprzód o 50; rt 90 — w prawo o 90°; pu — rysuje linię; pd — opuść pióro.', 1 / 2),
        ('fd 50 — naprzód o 50; rt 90 — w prawo o 90°; pu — podnieś pióro; pd — pióro w dół, ale nie rysuje.', 1 / 2),
    ],
    'vec-u-baza-zmiana': [
        ('Rozwiązujemy α(1,1) + β(1,−1) = (2,1): α + β = 2, α − β = 1, więc α = 3/2, β = 1/2. Współrzędne: (3/2, 1/2).', 1),
        ('Macierz bazy z kolumnami (1,1) i (1,−1); mnożymy przez macierz odwrotną: współrzędne (1,5; 0,5).', 1),
        ('α + β = 2, α − β = 1, więc (1/2, 3/2).', 1 / 2),
        ('Współrzędne to (3/2, 1/2).', 1 / 2),
        ('α + β = 2, α − β = 1.', 1 / 2),
        ('(2, 1) w każdej bazie.', 0),
        ('α + β = 2, α − β = 1, więc (3/2, 1/2) lub (1/2, 3/2).', 1 / 2),
        ('a + b = 2, a − b = 1, czyli (a, b) = (3/2, 1/2)', 1),
    ],
}


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(key, answer, expected, id=f"{key}-review-{index}")
    for key, cases in _REVIEW_CASES.items()
    for index, (answer, expected) in enumerate(cases)
])
def test_review_cases_for_remaining_cards(key, answer, expected):
    _check(key, answer, expected)

"""Formaty danych: JSON (JSONPath), XML (XPath), CSV, YAML + przetwarzanie realne w Pythonie."""
from __future__ import annotations

import json
import re

from . import Task, any_group, contains_all, register
from ..util import first_json

_T: list[Task] = []


def fill() -> None:
    register(_T)


ORDERS_JSON = {
    "orders": [
        {"id": 1, "status": "paid", "items": [{"sku": "A1", "qty": 2, "price": 10.5}]},
        {"id": 2, "status": "refunded", "items": [{"sku": "B2", "qty": 1, "price": 99.0}]},
        {"id": 3, "status": "paid", "items": [{"sku": "A1", "qty": 1, "price": 10.5},
                                              {"sku": "C3", "qty": 4, "price": 2.0}]},
    ]
}

_T += [
    Task(
        key="json-jsonpath", domain="json", difficulty=2, lang="pl",
        title="JSONPath: wybór danych",
        prompt=(
            "Masz dokument JSON:\n```json\n" + json.dumps(ORDERS_JSON, ensure_ascii=False, indent=2) + "\n```\n"
            "Napisz wyrażenie **JSONPath**, które zwróci `sku` wszystkich pozycji z zamówień o statusie `paid`.\n"
            "Format: `JSONPath: <wyrażenie>`."
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _jsonpath(text),
        expect="$.orders[?(@.status=='paid')].items[*].sku",
    ),
    Task(
        key="json-transform", domain="json", difficulty=2, lang="pl",
        title="Transformacja JSON (Python)",
        prompt=(
            "Napisz `total_by_sku(data)` zwracające dict `{sku: suma(qty*price)}` dla wszystkich zamówień.\n"
            "Test używa struktury:\n```json\n" + json.dumps(ORDERS_JSON, ensure_ascii=False) + "\n```\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
import json
DATA = json.loads(open('orders.json').read())

def _test():
    r = total_by_sku(DATA)
    assert abs(r['A1'] - 31.5) < 1e-9, r
    assert abs(r['B2'] - 99.0) < 1e-9, r
    assert abs(r['C3'] - 8.0) < 1e-9, r
    assert len(r) == 3, r
    print('PASS')

_test()
""",
        data_files={"orders.json": json.dumps(ORDERS_JSON)},
        solution="""
def total_by_sku(data):
    out = {}
    for order in data['orders']:
        for item in order['items']:
            out[item['sku']] = out.get(item['sku'], 0) + item['qty'] * item['price']
    return out
""",
        expect="A1=31.5, B2=99.0, C3=8.0",
    ),
    Task(
        key="json-merge-patch", domain="json", difficulty=3, lang="pl",
        title="JSON Merge Patch (RFC 7386)",
        prompt=(
            "Napisz `merge_patch(target, patch)` zgodne z RFC 7386: klucz o wartości `None` usuwa pole, "
            "obiekty są scalane rekurencyjnie, wartości skalarne nadpisują, listy są zastępowane w całości.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        test_code="""
def _test():
    assert merge_patch({'a': 1, 'b': 2}, {'b': 3}) == {'a': 1, 'b': 3}
    assert merge_patch({'a': 1, 'b': 2}, {'b': None}) == {'a': 1}
    assert merge_patch({'a': {'x': 1, 'y': 2}}, {'a': {'y': 3}}) == {'a': {'x': 1, 'y': 3}}
    assert merge_patch({'l': [1, 2]}, {'l': [3]}) == {'l': [3]}
    assert merge_patch({'a': 1}, {'a': {'nested': True}}) == {'a': {'nested': True}}
    print('PASS')

_test()
""",
        solution="""
def merge_patch(target, patch):
    if not isinstance(patch, dict):
        return patch
    if not isinstance(target, dict):
        target = {}
    out = dict(target)
    for key, value in patch.items():
        if value is None:
            out.pop(key, None)
        else:
            out[key] = merge_patch(out.get(key), value)
    return out
""",
        expect="RFC 7386",
    ),
    Task(
        key="xml-xpath", domain="xml", difficulty=2, lang="pl",
        title="XPath: wybór węzłów",
        prompt=(
            "Masz dokument XML:\n"
            "```xml\n<library><book id=\"1\" genre=\"scifi\"><title>Dune</title><year>1965</year></book>\n"
            "<book id=\"2\" genre=\"fantasy\"><title>Hobbit</title><year>1937</year></book>\n"
            "<book id=\"3\" genre=\"scifi\"><title>Solaris</title><year>1961</year></book></library>\n```\n"
            "Napisz wyrażenie **XPath** zwracające tytuły książek gatunku `scifi` wydanych po 1960.\n"
            "Format: `XPath: <wyrażenie>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _xpath(text),
        expect="//book[@genre='scifi' and year>1960]/title",
    ),
    Task(
        key="xml-parse", domain="xml", difficulty=2, lang="pl",
        title="Parsowanie XML (Python)",
        prompt=(
            "Napisz `scifi_titles(xml_text)` zwracające listę tytułów książek z atrybutem genre='scifi' "
            "i rokiem > 1960, w kolejności dokumentu. Użyj `xml.etree.ElementTree`.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        data_files={
            "library.xml": (
                '<library><book id="1" genre="scifi"><title>Dune</title><year>1965</year></book>'
                '<book id="2" genre="fantasy"><title>Hobbit</title><year>1937</year></book>'
                '<book id="3" genre="scifi"><title>Solaris</title><year>1961</year></book>'
                '<book id="4" genre="scifi"><title>Foundation</title><year>1951</year></book></library>'
            )
        },
        test_code="""
def _test():
    xml = open('library.xml').read()
    r = scifi_titles(xml)
    assert r == ['Dune', 'Solaris'], r
    print('PASS')

_test()
""",
        solution="""
import xml.etree.ElementTree as ET

def scifi_titles(xml_text):
    root = ET.fromstring(xml_text)
    out = []
    for book in root.findall('book'):
        if book.get('genre') == 'scifi':
            year = int(book.findtext('year'))
            if year > 1960:
                out.append(book.findtext('title'))
    return out
""",
        expect="['Dune', 'Solaris']",
    ),
    Task(
        key="csv-parser", domain="csv", difficulty=3, lang="pl", tags=["edge"],
        title="CSV: wielolinijkowe pola w cudzysłowach",
        prompt=(
            "Napisz `parsuj_csv(tekst)`, które zamienia CAŁY tekst CSV na listę wierszy (lista list "
            "pól). Pole w cudzysłowie może zawierać przecinek ORAZ znak nowej linii — taki wiersz "
            "zajmuje kilka linii tekstu i musi zostać scalony w jeden rekord. Podwójny cudzysłów "
            "w polu zapisuje się jako dwa znaki.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=900, kind="code",
        test_code="""\
def _test():
    q = chr(34)
    nl = chr(10)
    # drugi rekord rozciaga sie na dwie linie tekstu: pole 'z<NL>w"v' jest w cudzyslowach
    txt = 'a,b,c' + nl + q + 'x,y' + q + ',' + q + 'z' + nl + 'w' + q + q + 'v' + q
    wynik = parsuj_csv(txt)
    assert wynik == [['a', 'b', 'c'], ['x,y', 'z' + nl + 'w' + q + 'v']], wynik
    assert parsuj_csv('') == []
    assert parsuj_csv(nl) == []
    assert parsuj_csv(q + q) == [['']]
    assert parsuj_csv('a,b' + chr(13) + nl + 'c,d' + chr(13) + nl) == [['a', 'b'], ['c', 'd']]
    assert parsuj_csv(q + 'x' + chr(13) + nl + 'y' + q) == [['x' + chr(13) + nl + 'y']]
    print('PASS')

_test()
""",
        solution="""\
def parsuj_csv(tekst):
    import csv
    import io
    return [wiersz for wiersz in csv.reader(io.StringIO(tekst, newline='')) if wiersz]
""",
        expect="pola wielolinijkowe scalane w jeden rekord",
    ),
    Task(
        key="csv-agregacja", domain="csv", difficulty=2, lang="pl",
        title="CSV: agregacja i formatowanie",
        prompt=(
            "Masz plik `revenue.csv` (kolumny: region;miesiac;kwota). Napisz `summary(path)`, które zwraca "
            "listę stringów `region: suma` posortowaną malejąco po sumie, z kwotami zaokrąglonymi do 2 miejsc "
            "(kropka dziesiętna, bez separatora tysięcy). Użyj modułu `csv` z `delimiter=';'`.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=800, kind="code",
        data_files={
            "revenue.csv": (
                "region;miesiac;kwota\nNorth;01;100.15\nSouth;01;50.00\nNorth;02;200.35\n"
                "South;02;25.10\nEast;01;10.00\nNorth;03;0.50\n"
            )
        },
        test_code=r"""
def _test():
    r = summary('revenue.csv')
    import re
    from decimal import Decimal
    assert len(r) == 3, r
    expected = [('North', Decimal('301.00')), ('South', Decimal('75.10')), ('East', Decimal('10.00'))]
    for item, (region, value) in zip(r, expected):
        assert isinstance(item, str), r
        match = re.fullmatch(r'([^:]+):\s*(-?\d+(?:\.\d{1,2})?)', item)
        assert match and match.group(1) == region and Decimal(match.group(2)) == value, r
    print('PASS')

_test()
""",
        solution="""
import csv

def summary(path):
    totals = {}
    with open(path, newline='', encoding='utf-8') as fh:
        for row in csv.DictReader(fh, delimiter=';'):
            totals[row['region']] = totals.get(row['region'], 0.0) + float(row['kwota'])
    ordered = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)
    return [f"{region}: {round(total, 2)}" for region, total in ordered]
""",
        expect="North: 301.00, South: 75.10, East: 10.00 (równoważne zapisy dziesiętne są dozwolone)",
    ),
    Task(
        key="yaml-safe-load", domain="json", difficulty=3, lang="pl",
        title="YAML: bezpieczne parsowanie i pułapki",
        prompt=(
            # F0486: w PyYAML 6 brak Loader to TypeError — grupy punktują
            # KONKLUZJE (TypeError, tylko-proste, rozszerzone, rozwinięcie,
            # limity, pin wersji), nie terminy z pytania.
            "Masz plik YAML z konfiguracją. W nowszych wersjach PyYAML `yaml.load` wymaga jawnego "
            "parametru — wyjaśnij dlaczego, czym różnią się wbudowane warianty ładowania, oraz jak "
            "zapobiec atakowi typu 'billion laughs'. Maksymalnie 4 zdania."
        ),
        max_tokens=400,
        evaluator=lambda text, _r=(""): _yaml_safety(text),
        expect="yaml.load może tworzyć obiekty Pythona; safe_load = tylko typy; billion laughs = rozwinięcie aliasów",
    ),
]


def _jsonpath(text: str) -> tuple[float, str]:
    import re as _re

    raw = text or ""
    # Wyrażenie spod etykiety (format) albo cała odpowiedź.
    m = _re.search(r"JSONPath\s*:\s*(.+)", raw, _re.I | _re.S)
    expr = (m.group(1).strip().splitlines()[0] if m else raw).strip(" `")
    nospace = expr.replace(" ", "")
    lowered = nospace.lower()
    filtr_kropka = bool(_re.search(r"@\.status\s*==\s*['\"]paid['\"]", expr, _re.I))
    filtr_nawias = bool(_re.search(r"@\[['\"]status['\"]\]\s*==\s*['\"]paid['\"]", expr, _re.I))
    checks = {
        # uwaga: napis „status=paid" to PODCIĄG „status==paid", więc trzeba sprawdzać
        # w kolejności od najdłuższego — inaczej `status=='paid'` nie jest tu łapane
        # F0477: RFC 9535 wymaga `==`; pojedyncze `=` to błąd dialektu.
        "filtr statusu == paid": filtr_kropka or filtr_nawias,
        "items": "items" in lowered,
        "wszystkie elementy [*]": "[*]" in nospace,
        # „sku na końcu" = koniec WYRAŻENIA, nie całej odpowiedzi: wzorzec ma po nim
        # jeszcze zdanie wyjaśnienia, przez co poprawna odpowiedź dostawała 0,80.
        # Po sku nie może być dalszej składni (. lub [); wyjaśnienie słowne może.
        "sku na końcu": bool(_re.search(r"\.\s*sku\b(?![\s]*[\.\[])|"
                                        r"\['sku'\](?![\s]*[\.\[])|"
                                        r'\["sku"\](?![\s]*[\.\[])', expr, _re.I)),
        "$ na początku": expr.startswith("$.") or expr.startswith("$["),
    }
    score = sum(checks.values()) / len(checks)
    # Pojedyncze `=` w filtrze (nie-RFC) tnie do 0.5, choćby reszta grała.
    if _re.search(r"status\s*=(?!=)|@\[['\"]status['\"]\]\s*=(?!=)", expr):
        score = min(score, 0.5)
        checks["pojedyncze = (nie-RFC)"] = False
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _xpath(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "")
    checks = {
        "book": "book" in body,
        "genre=scifi": "genre='scifi'" in body.lower() or 'genre="scifi"' in body,
        "rok > 1960": "year>1960" in body or "1960<year" in body,
        "title": body.lower().rstrip(".`'\"").endswith("title"),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _yaml_safety(text: str) -> tuple[float, str]:
    # Martwy przy aktywnym attach() (efektywne są grupy z _grupy_ocena) —
    # synchronizowany z F0486 na wypadek odpięcia.
    body = (text or "").lower()
    checks = {
        "jawny loader": any(k in body for k in ("typeerror", "niejawny", "domyśln", "domysln", "konstruował", "konstruowal")),
        "tylko proste": any(k in body for k in ("tylko proste", "tylko typy", "skalary", "ograniczon")),
        "rozszerzone": any(k in body for k in ("rozszerzone", "timestamp", "full", "więcej typów", "wiecej typow")),
        "wykonanie kodu/obiektów": any(k in body for k in ("obiekt", "wykon", "konstruktor", "arbitraln")),
        "rozwinięcie aliasów": any(k in body for k in ("rozwin", "alias", "wykładnicz", "wykladnicz", "bomba")),
        "limity": any(k in body for k in ("limit", "rozmiar", "głębokoś", "glebokos", "maksymaln", "odrzuc")),
        "pin wersji": any(k in body for k in ("wersji 6", "wersja 6", "pyyaml 6", "szóstej", "szostej", "od 6")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

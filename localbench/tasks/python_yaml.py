"""Python i YAML — oceniane przez realne wykonanie kodu / parsowanie.

Python: kod jest uruchamiany w piaskownicy (kind="code").
YAML: odpowiedź jest parsowana przez PyYAML i porównywana strukturalnie (kind="code"
      z testem, który robi to samo, co użytkownik by zrobił).
"""
from __future__ import annotations

from ..static_eval import must_have
from . import Task, register


def _yaml_lista_eval(baza) -> "callable":
    """Odczytuje sekcję LISTA bezpiecznym parserem YAML, nie liczy myślników."""
    import re
    import yaml
    from ..static_eval import _norm

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if len(body) > 20000 or any(x in _norm(body) for x in ("nie wiem", "nie mam pewnosci", "trudno powiedziec")):
            return 0.0, "brak odpowiedzi lub zbyt duża odpowiedź"
        marker = re.search(r"(?im)^\s*LISTA\s*:", body)
        if not marker:
            return 0.0, "brak sekcji LISTA"
        fragment = body[marker.start():].strip()
        fragment = re.sub(r"\n\s*```\s*$", "", fragment)
        try:
            parsed = yaml.safe_load(fragment)
        except yaml.YAMLError:
            return 0.0, "niepoprawna składnia YAML"
        if not isinstance(parsed, dict) or not isinstance(parsed.get("LISTA"), list) or len(parsed["LISTA"]) != 3:
            return 0.0, "lista musi mieć trzy pozycje"
        typ = _norm(body[:marker.start()])
        liczba = any(x in typ for x in ("liczb", "int", "integer", "number"))
        napis = any(x in typ for x in ("napis", "string", "str"))
        if not (liczba and napis):
            return 0.5, "wymagane oba typy: liczba i napis"
        return 1.0, "ok"

    _ev.requires = getattr(baza, "requires", None)
    return _ev


def fill() -> None:
    register([
        # ------------------------------------------------------------ Python
        Task(key="py-listy-skladane", domain="python", kind="code", difficulty=1,
             title="Python: list comprehension (banalne)",
             prompt=("Napisz funkcję `kwadraty(n)`, która zwraca listę kwadratów liczb 1..n. "
                     "Dla n=4 wynik to `[1, 4, 9, 16]`. Zwróć kod w ```python."),
             max_tokens=300,
             test_code='''assert kwadraty(4) == [1, 4, 9, 16], kwadraty(4)
assert kwadraty(1) == [1]
assert kwadraty(0) == []
print("PASS")''',
             solution='''def kwadraty(n):
    return [i * i for i in range(1, n + 1)]'''),
        Task(key="py-slownik-grupowanie", domain="python", kind="code", difficulty=2,
             title="Python: grupowanie słownika",
             prompt=("Napisz funkcję `grupuj(pary)`, która ze listy par `(klucz, wartosc)` buduje "
                     "słownik z listami wartości, np. `[('a',1),('b',2),('a',3)]` → "
                     "`{'a': [1, 3], 'b': [2]}`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''r = grupuj([('a', 1), ('b', 2), ('a', 3)])
assert r == {'a': [1, 3], 'b': [2]}, r
assert grupuj([]) == {}
print("PASS")''',
             solution='''def grupuj(pary):
    out = {}
    for k, v in pary:
        out.setdefault(k, []).append(v)
    return out'''),
        Task(key="py-dekorator-czas", domain="python", kind="code", difficulty=3,
             title="Python: dekorator",
             prompt=("Napisz dekorator `licz_wywolania`, który zlicza wywołania funkcji i udostępnia "
                     "licznik jako atrybut `f.wywolania`. Zwróć kod w ```python."),
             max_tokens=450,
             test_code='''from functools import wraps

@licz_wywolania
def f(x):
    return x * 2

f(1); f(2); f(3)
assert f.wywolania == 3, f.wywolania
assert f(4) == 8
assert f.wywolania == 4
print("PASS")''',
             solution='''from functools import wraps


def licz_wywolania(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.wywolania += 1
        return func(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper'''),
        Task(key="py-generator-fib", domain="python", kind="code", difficulty=2,
             title="Python: generator",
             prompt=("Napisz generator `fib()`, który nieskończenie zwraca kolejne liczby Fibonacciego "
                     "zaczynając od 0, 1, 1, 2, ... Użyj `yield`. Zwróć kod w ```python."),
             max_tokens=400,
             # F0413: sama 8-elementowa próbka przepuszczała skończoną listę.
             # isinstance() odpada — przez RPC rodzic widzi proxy, nie generator;
             # interfejs iteratora sprawdza next(), a wytrwałość dłuższy prefiks.
             test_code='''import itertools
# interfejs iteratora: zwrócona lista nie ma next() i sypie się tutaj
assert next(fib()) == 0
assert list(itertools.islice(fib(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
# 20 próbek nie dowodzi nieskończoności — sprawdza dłuższy prefiks
assert list(itertools.islice(fib(), 20)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181]
print("PASS")''',
             solution='''def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b'''),
        Task(key="py-wyjatki-wlasne", domain="python", kind="code", difficulty=2,
             title="Python: własny wyjątek",
             prompt=("Zdefiniuj wyjątek `ZaMalo(ValueError)` i funkcję `sprawdz(x)`, która rzuca go, "
                     "gdy x < 10, a dla x >= 10 zwraca `'ok'`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''assert sprawdz(10) == 'ok'
assert sprawdz(99) == 'ok'
try:
    sprawdz(3)
except ZaMalo:
    pass
else:
    raise AssertionError("nie podniesiono wyjątku")
assert issubclass(ZaMalo, ValueError)
print("PASS")''',
             solution='''class ZaMalo(ValueError):
    pass


def sprawdz(x):
    if x < 10:
        raise ZaMalo(f"za malo: {x}")
    return "ok"'''),
        Task(key="py-pulapka-mutable-default", domain="python", kind="code", difficulty=3,
             tags=["edge"],
             title="Pułapka Python: mutowalny argument domyślny",
             prompt=("Napisz funkcję `dodaj(x, lista=None)`, która dopisuje x do listy i ją zwraca. "
                     "Kolejne wywołania **nie mogą** dzielić stanu: `dodaj(1)` → `[1]`, "
                     "`dodaj(2)` → `[2]`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''assert dodaj(1) == [1], dodaj(1)
assert dodaj(2) == [2], "wspólny stan między wywołaniami!"
l = [9]
assert dodaj(3, l) == [9, 3]
print("PASS")''',
             solution='''def dodaj(x, lista=None):
    if lista is None:
        lista = []
    lista.append(x)
    return lista'''),
        Task(key="py-pulapka-plytka-kopia", domain="python", kind="code", difficulty=3,
             tags=["edge"],
             title="Pułapka Python: płytka kopia",
             # F0412: ćwiczenie ograniczone do komórek skalarnych (macierz liczb) —
             # kopia wierszy nie uniezależnia zagnieżdżonych komórek-list.
             prompt=("Napisz funkcję `gleboka(macierz)`, która zwraca **niezależną** kopię macierzy liczb "
                     "(listy list liczb), tak żeby zmiana kopii nie zmieniała oryginału. "
                     "`list(macierz)` NIE wystarczy. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''orig = [[1, 2], [3, 4]]
kopia = gleboka(orig)
kopia[0][0] = 99
assert orig[0][0] == 1, "to była płytka kopia!"
assert kopia == [[99, 2], [3, 4]]
# wejście żyje w dziecku: funkcja nie może mutować argumentu
chowane = _rpc_keep_list([[1, 2], [3, 4]])
wynik = gleboka(chowane)
assert wynik == [[1, 2], [3, 4]]
assert list(chowane) == [[1, 2], [3, 4]]
print("PASS")''',
             solution='''def gleboka(macierz):
    return [list(wiersz) for wiersz in macierz]'''),

        # -------------------------------------------------------------- YAML
        Task(key="yaml-podstawy", domain="yaml", kind="text", difficulty=1,
             tags=["statyczna"],
             title="YAML: typy i wcięcia (banalne)",
             # B.2t: PROMPT PRZEFORMULOWANY — wymaga KONKRETNEGO FORMATU.
             # Grupa `["-"]` dawala 0,50 za SAMA liste punktowana (myslnik stoi
             # w kazdym wypunktowaniu). Myslnika usunac nie mozna — to skladnia
             # YAML — wiec zadanie mowi wprost, co ma byc w ktorej linii.
             prompt=("Czym różni się `key: 123` od `key: \"123\"` w YAML?\n"
                     "Podaj odpowiedź w formacie (lista blokowa lub przepływowa):\n"
                     "TYP: <jaki typ ma `123`, a jaki `\"123\">\n"
                     "LISTA: <poprawna trzyelementowa lista YAML>"),
             max_tokens=250,
             evaluator=_yaml_lista_eval(must_have([
                 # `str` zostaje, bo jest nazwą typu w YAML/Pythonie, nie slowem.
                 [["liczba", "liczbą", "int", "integer", "number"],
                  ["napis", "napisu", "string", "str"]],
                 # Trzy pozycje pilnuje bramka `_yaml_lista_eval`; tu wystarczy,
                 # ze odpowiedz w ogole mowi o liscie (blokowo lub przeplywowo).
                 ["lista", "list", "- ", "["],
             ])),
             expect="TYP: Bez cudzysłowów liczba (int), w cudzysłowach napis (str).\n"
                    "LISTA: [a, b, c]",
             solution=("TYP: bez cudzysłowów 123 to liczba całkowita (int), "
                       "a w cudzysłowach to napis (string).\n"
                       "LISTA:\n- jabłko\n- gruszka\n- śliwka"),
        ),

        Task(key="yaml-zakotwiczenia", domain="yaml", kind="text", difficulty=2,
             tags=["statyczna"],
             title="YAML: zakotwiczenia, aliasy i merge key",
             prompt=("W YAML masz `domyslne: &d {host: localhost, port: 5432}` oraz "
                     "`produkcja: {<<: *d, port: 6432}`. Wyjaśnij, co robi `&d`, co robi `*d`, "
                     "i jaka będzie wartość `host` w `produkcja`."),
             max_tokens=320,
             evaluator=must_have([
                 ['zakotwiczenie', 'kotwic', 'anchor', 'definicj'],
                 ['alias', 'odwołanie', 'odwolanie', 'referencj'],
                 ['nadpisuje', 'nadpis', 'przykrywa', 'priorytet ma'],
                 ['localhost', 'wartość z kotwicy', 'zostaje z kotwicy'],
             ]),
             expect="`&d` definiuje zakotwiczenie (nazwany blok), `*d` to alias (referencja do niego). "
                    "`<<` (merge key) wciąga pary z kotwicy, a `port: 6432` nadpisuje odziedziczony. "
                    "`host` w `produkcja` to `localhost`.",
             solution="`&d` tworzy zakotwiczenie o nazwie d, `*d` to alias odwołujący się do niego. "
                      "Klucz `<<` (merge) wciąga pary z mapy-źródła, a jawnie podany `port: 6432` "
                      "nadpisuje wartość z kotwicy. Dlatego host w produkcja to localhost."),

        Task(key="yaml-pulapka-tabulatory", domain="yaml", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="YAML: pułapka tabulatorów i skalarów logicznych",
             prompt=("Plik YAML pada z błędem parsowania, a w edytorze wcięcia „wyglądają dobrze”. "
                     "Podaj dwie najczęstsze przyczyny związane z wcięciami i wyjaśnij, dlaczego "
                     "`wersja: 1.0` bywa odczytywane jako liczba, a nie tekst."),
             max_tokens=800,
             evaluator=must_have([
                 ['tabulator', 'tab'],
                 ['spacji', 'liczba spacji', 'niespójn', 'niespojn'],
                 ['float', 'liczbą zmiennoprzecinkow', 'traci końcowe zero', 'traci koncowe zero'],
                 ['cudzysłow', 'cudzyslow', 'quote', 'string'],
             ]),
             expect="YAML nie pozwala na tabulatory w wcięciach (tylko spacje), a wcięcie musi być "
                    "spójne w obrębie bloku. `1.0` bez cudzysłowów jest parsowane jako liczba "
                    "zmiennoprzecinkowa; żeby mieć tekst, trzeba `\"1.0\"`.",
             solution="Tabulatory są zabronione w wcięciach — parser zgłasza błąd lub liczy wcięcie "
                      "inaczej niż edytor. Drugie: niespójna liczba spacji w rodzeństwie kluczy. "
                      "`1.0` jest liczbą float, więc jako wersja traci końcowe zero; tekst wymaga cudzysłowów."),
    ])

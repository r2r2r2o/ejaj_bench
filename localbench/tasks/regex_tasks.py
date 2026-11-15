"""Wyrażenia regularne: pisanie wzorców (oceniane realnie przez `re`) i rozumienie zachowania."""
from __future__ import annotations

from . import Task, register
from ._ext import kw, rx

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    Task(key="rx-pesel", domain="regex", difficulty=2, lang="pl", title="Regex: walidacja PESEL",
         prompt=("Napisz wyrażenie regularne dopasowujące **poprawnie sformatowany** PESEL (11 cyfr) "
                 "jako cały string. Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=rx([("44051401359", True), ("12345678901", True), ("1234567890", False),
                       ("123456789012", False), ("4405140135a", False)]),
         expect=r"^\d{11}$"),
    Task(key="rx-email", domain="regex", difficulty=2, lang="pl", title="Regex: uproszczona walidacja e-maila",
         prompt=("Napisz regex dla e-maili w formacie `nazwa@domena.tld` (litery, cyfry, kropka, minus w nazwie; "
                 "TLD 2-6 liter). Nie musi być RFC 5322. Zwróć sam wzorzec w ```regex."),
         max_tokens=400,
         evaluator=rx([("jan.kowalski@example.com", True), ("a-b1@x.io", True), ("bez-malpy.example.com", False),
                       ("jan@example", False), ("@example.com", False)]),
         expect=r"^[\w.+-]+@[\w-]+\.[A-Za-z]{2,6}$"),
    Task(key="rx-datetime", domain="regex", difficulty=2, lang="pl", title="Regex: data ISO + godzina",
         prompt=("Napisz regex dopasowujący `RRRR-MM-DD HH:MM` (dokładnie ten format, 24h). "
                 "Zwróć sam wzorzec w ```regex."),
         max_tokens=450,
         evaluator=rx([("2026-11-10 02:15", True), ("1999-01-01 23:59", True), ("2026-11-10T02:15", False),
                       ("26-11-10 02:15", False), ("2026-11-10 2:15", False)]),
         expect=r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$"),
    Task(key="rx-slowa-palindrom", domain="regex", difficulty=3, lang="pl", title="Regex: powtórzone słowo",
         prompt=("Napisz regex, który znajdzie **dwa razy to samo słowo pod rząd** (np. „to to”, „the the”) "
                 "z użyciem backreference. Zwróć sam wzorzec w ```regex."),
         max_tokens=300,
         evaluator=rx([("to to jest", True), ("the the end", True), ("to jest to", False), ("word word!", True)]),
         expect=r"\b(\w+)\s+\1\b"),
    Task(key="rx-ipv4", domain="regex", difficulty=3, lang="pl", title="Regex: adres IPv4",
         prompt=("Napisz regex dopasowujący poprawny adres IPv4 (każdy oktet 0-255). "
                 "Nie musi odrzucać wiodących zer w oktetach, ale musi odrzucać 256+. "
                 "Zwróć sam wzorzec w ```regex."),
         max_tokens=350,
         evaluator=rx([("192.168.0.1", True), ("255.255.255.255", True), ("256.1.1.1", False),
                       ("1.2.3", False), ("10.0.0.300", False)]),
         expect=r"^((25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)$"),
    Task(key="rx-greedy", domain="regex", difficulty=2, lang="pl", title="Regex: greedy vs lazy",
         prompt=("Czym różni się `.*` od `.*?`? Dla tekstu `<a><b>` wskaż, co dopasuje `<.*>` a co `<.*?>`. "
                 "Format: `greedy: <...>, lazy: <...>`"),
         max_tokens=550,
         evaluator=kw([("greedy cały", ["<a><b>", "a><b"]), ("lazy pierwszy", ["<a>"]),
                       ("wyjaśnienie", ["zachłann", "zachlan", "greedy", "leniw", "lazy", "najdłuższ", "najdluzsz", "minimaln"])]),
         expect="greedy: <a><b> (bierze najdłuższe możliwe dopasowanie), lazy: <a> (kończy na pierwszym >)."),
    Task(key="rx-lookahead-json", domain="regex", difficulty=3, lang="pl", title="Pułapka: regex a JSON",
         prompt=("Dlaczego parsowanie JSON-a wyrażeniem regularnym jest złym pomysłem? Podaj dwa konkretne "
                 "przypadki, w których regex zawodzi, i jedno poprawne podejście."),
         max_tokens=1000,
         evaluator=kw([("zagnieżdżenie", ["zagnieżdż", "zagniezdz", "nested", "poziom", "rekuren"]),
                       ("napisy/cytaty", ["cudzysł", "cudzysl", "string", "escape", "znak w znaku", "\\\"", "wewnątrz napisu"]),
                       ("poprawne podejście", ["json.loads", "parser", "parsow", "json library", "bibliotek", "deserializ"])]),
         expect="Regex nie obsługuje rekurencyjnych struktur (dowolne zagnieżdżenie) ani poprawnie napisów "
                "z escapowanymi cudzysłowami/klamerami w środku. Poprawnie: prawdziwy parser (`json.loads`)."),
    Task(key="rx-kody-pl", domain="regex", difficulty=2, lang="pl", title="Regex: wyciąganie kodu pocztowego",
         prompt=("Z tekstu wyciągnij polskie kody pocztowe w formacie `XX-XXX`. Napisz wzorzec i użyj go tak, "
                 "żeby wyciągał listę wszystkich kodów z tekstu (np. `re.findall`). Zwróć kod python w ```python.\n\n"
                 "Tekst: `Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.`"),
         max_tokens=400, kind="code",
         test_code="""
def _test():
    import re as _re
    text = 'Firma A, 15-001 Bialystok; Firma B, 00-950 Warszawa; kod bledny 15001.'
    # WZORZEC MUSI POCHODZIĆ Z ODPOWIEDZI. Wcześniej test liczył `found` własnym
    # regexem, a `RE` z odpowiedzi sprawdzał tylko „jeśli istnieje" — więc sam
    # `print(1)` dostawał pełny punkt (błąd wykryty przebiegiem negatywnym).
    assert 'RE' in globals(), "brak zmiennej RE z wzorcem w odpowiedzi"
    wzorzec = globals()['RE']
    assert isinstance(wzorzec, str) and wzorzec.strip(), f"RE nie jest wzorcem: {wzorzec!r}"
    found = _re.findall(wzorzec, text)
    assert found == ['15-001', '00-950'], f"wzorzec {wzorzec!r} dał {found}"
    # a jeśli model dał funkcję, ona też musi działać
    if 'kody' in globals():
        assert globals()['kody'](text) == ['15-001', '00-950'], globals()['kody'](text)
    print('PASS')

_test()
""",
         solution="""import re

RE = r"\\b\\d{2}-\\d{3}\\b"


def kody(text):
    return re.findall(RE, text)
"""),
    Task(key="rx-sub-cenzura", domain="regex", difficulty=2, lang="pl", title="Regex: cenzura słów",
         prompt=("Zamień pierwszeństwo: napisz w Pythonie funkcję `censor(text)`, która zamienia wybrane słowa "
                 "(np. `idiota`, `głupi` — niezależnie od wielkości liter) na gwiazdki tej samej długości. "
                 "Zwróć kod w ```python."),
         max_tokens=500, kind="code",
         test_code="""
def _test():
    assert 'idiota' not in censor('To idiota.'), censor('To idiota.')
    assert '*'.join([''] * 7) in censor('To IDIOTA!'), censor('To IDIOTA!')
    assert censor('Ile masz lat?') == 'Ile masz lat?'
    print('PASS')

_test()
""",
         solution="""import re

WZORCE = re.compile(r'idiota|głupi', re.IGNORECASE)


def censor(text):
    return WZORCE.sub(lambda m: '*' * len(m.group()), text)
"""),
    Task(key="rx-nazwane-grupy", domain="regex", difficulty=3, lang="pl", title="Regex: nazwane grupy",
         prompt=("Napisz wzorzec z **nazwanymi grupami** wyciągający z logu `2026-11-10 ERROR user=jan` datę, "
                 "poziom i użytkownika. Zwróć wzorzec w ```regex oraz jedno zdanie, jak odczytać grupy w Pythonie."),
         max_tokens=350,
         evaluator=lambda text, _r=(""): _named(text),
         expect=r"(?P<data>\d{4}-\d{2}-\d{2}) (?P<poziom>[A-Z]+) user=(?P<user>\w+) ; m.group('data') / m.groupdict()"),
    Task(key="rx-flagi", domain="regex", difficulty=2, lang="pl", title="Regex: flagi",
         prompt=("Co robią flagi `re.IGNORECASE`, `re.MULTILINE` i `re.DOTALL`? Podaj po jednym zdaniu, "
                 "a dla `re.MULTILINE` podaj, jak zmienia działanie `^` i `$`."),
         max_tokens=300,
         evaluator=kw([("ignor", ["wielkoś", "wielkos", "case", "ignor"]),
                       ("multiline", ["każdej linii", "kazdej linii", "początku linii", "poczatku linii",
                                      "koniec każdej", "multiline"]),
                       ("dotall", ["nowej linii", "nowa linia", "znak nowej", "dotall", "wszystkie znaki"])]),
         expect="IGNORECASE: ignoruje wielkość liter. MULTILINE: ^ i $ dopasowują początek/koniec każdej linii, "
                "nie całego stringa. DOTALL: `.` dopasowuje też znak nowej linii."),
    Task(key="rx-pulapka-cena", domain="regex", difficulty=3, lang="pl", title="Pułapka: przecinek vs kropka",
         prompt=("Masz dopasować cenę „1 234,56 zł”. Dlaczego `\\d+,\\d{2}` jest błędne? "
                 "Podaj poprawny wzorzec w ```regex, uwzględniający separator tysięcy (spacja lub kropka)."),
         max_tokens=400,
         evaluator=rx([("1 234,56 zł", True), ("1234,56 zł", True), ("1.234,56 zł", True), ("1234.56 zł", False), ("12 zł", False)]),
         expect=r"^(?:\d{1,3}(?:[ .]\d{3})+|\d+),\d{2} zł$"),
    Task(key="rx-replace-format", domain="regex", difficulty=3, lang="pl", title="Regex: zamiana formatu daty",
         prompt=("Zamień w Pythonie wszystkie daty `DD.MM.RRRR` na `RRRR-MM-DD` za pomocą `re.sub` z grupami. "
                 "Zwróć funkcję `fix_dates(text)` w ```python."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert fix_dates('Start 05.03.2024, koniec 31.12.2026.') == 'Start 2024-03-05, koniec 2026-12-31.', fix_dates('Start 05.03.2024, koniec 31.12.2026.')
    assert fix_dates('brak daty') == 'brak daty'
    print('PASS')

_test()
""",
         solution="""import re


def fix_dates(text):
    return re.sub(r'(\\d{2})\\.(\\d{2})\\.(\\d{4})', r'\\3-\\2-\\1', text)
"""),
]


def _named(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {
        "grupa data": "?p<data>" in body.lower(),
        "grupa poziom": "?p<poziom>" in body.lower() or "?p<level>" in body.lower(),
        "grupa user": "?p<user>" in body.lower() or "?p<użytkownik>" in body.lower(),
        "odczyt grupy": "group(" in body.lower() or "groupdict" in body.lower(),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

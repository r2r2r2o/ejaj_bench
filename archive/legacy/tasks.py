"""Zestaw zadan jakosciowych z automatyczna, deterministyczna ocena.

Kazde zadanie ma wbudowany "sprawdzian" - nie uzywamy sedziego LLM, wiec wyniki sa powtarzalne.
Kategorie: wiedza, rozumowanie, matematyka, instrukcje, kod, polski.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Callable

from .util import extract_code, first_json, normalize, numbers


@dataclass
class Task:
    key: str
    category: str
    title: str
    prompt: str
    system: str = (
        "Jesteś precyzyjnym asystentem. Odpowiadasz krótko i konkretnie, po polsku, "
        "chyba że zadanie mówi inaczej."
    )
    max_tokens: int = 512
    stop: list[str] = field(default_factory=list)
    json_schema: dict | None = None
    kind: str = "text"                  # text | code | json
    test_code: str | None = None        # dla kind="code": kod dopinany do odpowiedzi modelu
    evaluator: Callable[[str, str], tuple[float, str]] | None = None
    reference: str = ""                 # oczekiwana odpowiedz (do raportu)


# --------------------------------------------------------------------------- helpery
def _all_present(text: str, needles: list[str]) -> tuple[bool, list[str]]:
    norm = normalize(text).replace(" ", "")
    missing = [n for n in needles if normalize(n).replace(" ", "") not in norm]
    return (not missing, missing)


def _check_keywords(*groups: list[str], min_hits: int = 1) -> Callable[[str, str], tuple[float, str]]:
    """Kazda grupa = akceptowane synonimy; punkt za kazda trafiona grupe."""

    def _ev(text: str, _reasoning: str) -> tuple[float, str]:
        norm = normalize(text)
        hits, missing = 0, []
        for group in groups:
            if any(normalize(alt) in norm for alt in group):
                hits += 1
            else:
                missing.append(group[0])
        score = hits / len(groups) if groups else 0.0
        detail = "trafione" if not missing else "brak: " + ", ".join(missing)
        return score, detail

    return _ev


def _eval_numbers(expected: list[float], tolerance: float = 0.0) -> Callable[[str, str], tuple[float, str]]:
    def _ev(text: str, _reasoning: str) -> tuple[float, str]:
        got = numbers(text)
        matched = 0
        for exp in expected:
            if any(abs(g - exp) <= tolerance for g in got):
                matched += 1
        return matched / len(expected), f"oczekiwane {expected}, znalezione {got[:8]}"

    return _ev


# --------------------------------------------------------------------------- zadania
TASKS: list[Task] = [
    # ---------------------------------------------------------------- WIEDZA
    Task(
        key="wiedza-stolice",
        category="wiedza",
        title="Stolice państw (4 fakty)",
        prompt=(
            "Podaj stolice następujących państw: Australia, Kanada, Brazylia, Indie.\n"
            "Format odpowiedzi - dokładnie cztery linie, każda w postaci `Państwo: stolica`."
        ),
        max_tokens=120,
        reference="Australia: Canberra, Kanada: Ottawa, Brazylia: Brasília, Indie: New Delhi",
        evaluator=_check_keywords(
            ["canberra"], ["ottawa"], ["brasilia", "brasília"], ["new delhi", "delhi"]
        ),
    ),
    Task(
        key="wiedza-dat",
        category="wiedza",
        title="Daty historyczne (3 fakty)",
        prompt=(
            "Podaj same liczby, każdą w nowej linii, bez komentarza:\n"
            "1) Rok przystąpienia Polski do Unii Europejskiej.\n"
            "2) Rok upadku muru berlińskiego.\n"
            "3) Rok lądowania człowieka na Księżycu."
        ),
        max_tokens=80,
        reference="2004, 1989, 1969",
        evaluator=_eval_numbers([2004, 1989, 1969]),
    ),
    # ------------------------------------------------------------ ROZUMOWANIE
    Task(
        key="rozum-procenty",
        category="rozumowanie",
        title="Zadanie tekstowe (zbiory)",
        prompt=(
            "W klasie jest 30 uczniów. 60% uczniów uczy się hiszpańskiego, a jedna trzecia uczniów "
            "uczących się hiszpańskiego uczy się także niemieckiego. Ilu uczniów uczy się obu języków?\n"
            "Odpowiedz w formacie: `Odpowiedź: <liczba> uczniów`."
        ),
        max_tokens=200,
        reference="6 uczniów",
        evaluator=_eval_numbers([6]),
    ),
    Task(
        key="rozum-logika",
        category="rozumowanie",
        title="Zagadka logiczna (kolejność)",
        prompt=(
            "Ania jest starsza od Bartka. Celina jest starsza od Ani. Dominik jest młodszy od Bartka.\n"
            "Kto jest najstarszy, a kto najmłodszy? Odpowiedz w formacie: "
            "`Najstarszy: <imię>, Najmłodszy: <imię>`."
        ),
        max_tokens=200,
        reference="Najstarsza: Celina, Najmłodszy: Dominik",
        evaluator=_check_keywords(["celina"], ["dominik"]),
    ),
    # ------------------------------------------------------------- MATEMATYKA
    Task(
        key="mat-dzialania",
        category="matematyka",
        title="Kolejność działań",
        prompt=(
            "Oblicz: 17 * 24 - 3^3 + 128 / 4.\n"
            "Pokaż wynik końcowy w formacie `Wynik: <liczba>`. Nie używaj kalkulatora zewnętrznego."
        ),
        max_tokens=300,
        reference="413",
        evaluator=_eval_numbers([413]),
    ),
    Task(
        key="mat-godzina",
        category="matematyka",
        title="Arytmetyka czasu",
        prompt=(
            "Pociąg wyjeżdża o 14:45 i jedzie 2 godziny 50 minut. O której godzinie przyjeżdża?\n"
            "Podaj samą godzinę w formacie 24-godzinnym, np. `12:00`."
        ),
        max_tokens=120,
        reference="17:35",
        evaluator=lambda text, _r: (
            1.0 if re.search(r"\b(17[:. ]?35|5[:. ]?35\s*(pm|p\.m\.))\b", normalize(text)) else 0.0,
            f"oczekiwane 17:35, odpowiedź: {text.strip()[:80]!r}",
        ),
    ),
    # ---------------------------------------------------------------- INSTRUKCJE
    Task(
        key="instr-3-slowa",
        category="instrukcje",
        title="Ścisły limit słów",
        prompt=(
            "Odpowiedz na pytanie: jakiego koloru jest bezchmurne niebo w ciągu dnia?\n"
            "Warunek: odpowiedź musi mieć DOKŁADNIE 3 słowa i nie może kończyć się kropką."
        ),
        max_tokens=80,
        reference="np. 'Niebo jest niebieskie' (3 słowa)",
        evaluator=lambda text, _r: (
            (
                1.0
                if len(re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", text)) == 3
                and "niebiesk" in normalize(text)
                else 0.0
            ),
            f"{len(re.findall(r'[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+', text))} słów: {text.strip()[:80]!r}",
        ),
    ),
    Task(
        key="instr-json",
        category="instrukcje",
        title="Ścisły JSON, bez markdownu",
        prompt=(
            "Zwróć WYŁĄCZNIE poprawny JSON (bez bloków markdown, bez komentarza) z dokładnie dwoma "
            "kluczami: `\"pierwiastek\"` i `\"symbol\"`, opisującymi pierwiastek o liczbie atomowej 26."
        ),
        max_tokens=120,
        kind="json",
        json_schema={
            "type": "object",
            "properties": {"pierwiastek": {"type": "string"}, "symbol": {"type": "string"}},
            "required": ["pierwiastek", "symbol"],
        },
        reference='{"pierwiastek": "żelazo", "symbol": "Fe"}',
        evaluator=lambda text, _r: _eval_element_json(text),
    ),
    Task(
        key="instr-zakaz",
        category="instrukcje",
        title="Zakazana litera (e)",
        prompt=(
            "Napisz jedno krótkie zdanie o kotach. Zakaz: nie możesz użyć litery `e` ani `E` "
            "(ani `ę`). Zdanie musi mieć co najmniej 3 słowa."
        ),
        max_tokens=120,
        reference="np. 'Kot chodzi po dachu.' (bez litery e)",
        evaluator=lambda text, _r: _eval_forbidden_letter(text, forbidden="eęEĘ"),
    ),
    # --------------------------------------------------------------------- KOD
    Task(
        key="kod-fizzbuzz",
        category="kod",
        title="FizzBuzz z wieloma dzielnikami",
        prompt=(
            "Napisz w Pythonie funkcję `fizzbuzz(n)`, która zwraca listę stringów dla liczb 1..n:\n"
            "- 'Fizz' gdy liczba podzielna przez 3,\n- 'Buzz' gdy podzielna przez 5,\n"
            "- 'FizzBuzz' gdy podzielna przez 15,\n- w przeciwnym razie liczba jako string.\n"
            "Zwróć tylko kod w jednym bloku ```python."
        ),
        max_tokens=600,
        kind="code",
        reference="klasyczny FizzBuzz",
        test_code="""
def _test():
    assert fizzbuzz(15) == ['1','2','Fizz','4','Buzz','Fizz','7','8','Fizz','Buzz','11','Fizz','13','14','FizzBuzz'], fizzbuzz(15)
    assert fizzbuzz(1) == ['1']
    assert fizzbuzz(0) == []
    assert fizzbuzz(3)[2] == 'Fizz'
    assert fizzbuzz(5)[4] == 'Buzz'
    print('PASS')

_test()
""",
    ),
    Task(
        key="kod-statystyki",
        category="kod",
        title="Funkcja z obsługą przypadków brzegowych",
        prompt=(
            "Napisz w Pythonie funkcję `stats(nums)`, która zwraca słownik "
            "`{'min': ..., 'max': ..., 'mean': ...}`.\n"
            "Wymagania: `mean` zaokrąglona do 2 miejsc po przecinku; dla pustej listy zwróć `None`; "
            "argument to lista liczb. Bez modułu `statistics`.\n"
            "Zwróć tylko kod w jednym bloku ```python."
        ),
        max_tokens=600,
        kind="code",
        reference="min/max/mean + None dla pustej listy",
        test_code="""
def _test():
    assert stats([]) is None, stats([])
    assert stats([4]) == {'min': 4, 'max': 4, 'mean': 4.0}, stats([4])
    r = stats([5, 1, 4, 2, 3])
    assert r['min'] == 1 and r['max'] == 5, r
    assert abs(r['mean'] - 3.0) < 1e-9, r
    r2 = stats([1, 2])
    assert abs(r2['mean'] - 1.5) < 1e-9, r2
    r3 = stats([10, 20, 30])
    assert abs(r3['mean'] - 20.0) < 1e-9, r3
    r4 = stats([1, 2, 2])
    assert abs(r4['mean'] - 1.67) < 1e-9, r4
    print('PASS')

_test()
""",
    ),
    Task(
        key="kod-liczby-rzymskie",
        category="kod",
        title="Konwersja liczb rzymskich (w obie strony)",
        prompt=(
            "Napisz w Pythonie dwie funkcje:\n"
            "`to_roman(n)` - zamienia liczbę całkowitą 1..3999 na liczbę rzymską (string),\n"
            "`from_roman(s)` - zamienia liczbę rzymską z powrotem na liczbę całkowitą.\n"
            "Zwróć tylko kod w jednym bloku ```python."
        ),
        max_tokens=900,
        kind="code",
        reference="to_roman(1994)='MCMXCIV'",
        test_code="""
def _test():
    cases = {1:'I', 4:'IV', 9:'IX', 40:'XL', 90:'XC', 400:'CD', 900:'CM', 1994:'MCMXCIV', 2024:'MMXXIV', 3999:'MMMCMXCIX'}
    for n, r in cases.items():
        assert to_roman(n) == r, (n, to_roman(n), r)
        assert from_roman(r) == n, (r, from_roman(r), n)
    for n in range(1, 400, 7):
        assert from_roman(to_roman(n)) == n, n
    print('PASS')

_test()
""",
    ),
    Task(
        key="kod-bugfix",
        category="kod",
        title="Naprawa błędu w gotowym kodzie",
        prompt=(
            "Poniższa funkcja ma błąd: dla list o parzystej długości zwraca złą medianę, "
            "a dla pustej listy rzuca wyjątek. Popraw ją i zwróć CAŁĄ poprawioną funkcję "
            "(sygnatura bez zmian) w jednym bloku ```python. Nie zmieniaj nazwy funkcji.\n\n"
            "```python\n"
            "def median(values):\n"
            "    values = sorted(values)\n"
            "    n = len(values)\n"
            "    mid = n // 2\n"
            "    if n % 2 == 1:\n"
            "        return values[mid]\n"
            "    return values[mid]\n"
            "```"
        ),
        max_tokens=600,
        kind="code",
        reference="parzysta długość: średnia dwóch środkowych; pusta lista: None",
        test_code="""
def _test():
    assert median([3, 1, 2]) == 2
    assert median([4, 2]) == 3.0 or median([4, 2]) == 3, median([4, 2])
    assert median([1, 2, 3, 4]) == 2.5, median([1, 2, 3, 4])
    assert median([]) is None, median([])
    assert median([7]) == 7
    assert median([10, 2, 8, 4]) == 6, median([10, 2, 8, 4])
    print('PASS')

_test()
""",
    ),
    # ------------------------------------------------------------------ POLSKI
    Task(
        key="pl-poprawnosc",
        category="polski",
        title="Korekta błędów językowych",
        prompt=(
            "Popraw zdanie, zachowując znaczenie: "
            "`Wczoraj poszłem do sklepu i kupiłem pięc jabłek.`\n"
            "Podaj tylko poprawione zdanie."
        ),
        max_tokens=120,
        reference="Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.",
        evaluator=_check_keywords(["poszedłem", "poszłam"], ["pięć", "piec", "5"]),
    ),
    Task(
        key="pl-idiom",
        category="polski",
        title="Znaczenie powiedzenia",
        prompt=(
            "Wyjaśnij jednym zdaniem, co znaczy powiedzenie „rzucać grochem o ścianę”. "
            "Nie używaj cytatu samego powiedzenia w wyjaśnieniu."
        ),
        max_tokens=150,
        reference="mówić/działać bezskutecznie, bez efektu",
        evaluator=_check_keywords(
            ["bezskuteczni", "na próżno", "bez efektu", "daremnie", "nie przynosi", "bez rezultatu", "marnować"]
        ),
    ),
    Task(
        key="pl-streszczenie",
        category="polski",
        title="Streszczenie ze ścisłym limitem",
        prompt=(
            "Streszcz poniższy tekst w maksymalnie 20 słowach. Zwróć tylko streszczenie.\n\n"
            "„Od 1 stycznia 2027 roku w Białymstoku zacznie obowiązywać strefa czystego transportu, "
            "obejmująca ścisłe centrum miasta. Wjazd do niej będą miały wyłącznie pojazdy elektryczne, "
            "wodorowe oraz te spełniające najnowsze normy emisji spalin. Mieszkańcy będą mogli do końca "
            "2027 roku wykupić tańsze abonamenty, a przedsiębiorcy dostaną dodatkowe pół roku na "
            "dostosowanie flot. Miasto planuje też rozbudowę sieci stacji ładowania oraz buspasów, "
            "które mają zachęcić do rezygnacji z samochodów spalinowych.”"
        ),
        max_tokens=200,
        reference="streszczenie o strefie czystego transportu w Białymstoku od 2027 r.",
        evaluator=lambda text, _r: _eval_summary(text),
    ),
]


# --------------------------------------------------------------------- evaluatory
def _eval_element_json(text: str) -> tuple[float, str]:
    data = first_json(text)
    if not isinstance(data, dict):
        return 0.0, "brak poprawnego obiektu JSON"
    if set(data.keys()) != {"pierwiastek", "symbol"}:
        return 0.0, f"klucze: {sorted(data.keys())}"
    ok_el = normalize(str(data["pierwiastek"])) in ("zelazo", "żelazo", "iron", "ferrum")
    ok_sym = str(data["symbol"]).strip().lower() == "fe"
    if ok_el and ok_sym:
        return 1.0, "ok"
    return 0.5, f"zawartość: {data}"


def _eval_forbidden_letter(text: str, forbidden: str) -> tuple[float, str]:
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", text)
    if len(words) < 3:
        return 0.0, f"za mało słów ({len(words)}): {text.strip()[:80]!r}"
    bad = [ch for ch in text if ch in forbidden]
    if bad:
        return 0.0, f"użyto zakazanej litery {set(bad)}: {text.strip()[:80]!r}"
    if not any(w.lower().startswith("kot") or "kot" in w.lower() for w in words):
        return 0.5, "brak słowa o kotach: " + text.strip()[:80]
    return 1.0, "ok"


def _fold(text: str) -> str:
    table = str.maketrans("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ", "acelnoszzACELNOSZZ")
    return (text or "").translate(table).lower()


def _eval_summary(text: str) -> tuple[float, str]:
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż0-9]+", text)
    n = len(words)
    norm = _fold(normalize(text))
    has_city = "bialymstok" in norm
    has_topic = "czyst" in norm and ("transport" in norm or "stref" in norm)
    if n > 20:
        return 0.0, f"{n} słów (limit 20)"
    if n == 0:
        return 0.0, "pusta odpowiedź"
    return (0.5 * has_city + 0.5 * has_topic), f"{n} słów, miasto={has_city}, temat={has_topic}"


def get_tasks(categories: list[str] | None = None, keys: list[str] | None = None) -> list[Task]:
    tasks = TASKS
    if categories:
        tasks = [t for t in tasks if t.category in categories]
    if keys:
        tasks = [t for t in tasks if t.key in keys]
    return tasks


def categories() -> list[str]:
    seen: list[str] = []
    for t in TASKS:
        if t.category not in seen:
            seen.append(t.category)
    return seen


def build_user_prompt(task: Task) -> str:
    return task.prompt


__all__ = ["Task", "TASKS", "get_tasks", "categories", "extract_code", "build_user_prompt"]

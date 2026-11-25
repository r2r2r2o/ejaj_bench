"""Zadania sztampowe/banalne (łatwy poziom): szybkie fakty, proste obliczenia, podstawy."""
from __future__ import annotations

from . import Task, register
from ._ext import git_required_actions
from ._ext import has_num, kw

_T: list[Task] = []


def fill() -> None:
    register(_T)


_T += [
    # --------------------------------------------------------------- wiedza
    Task(key="basic-stolica-francji", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: stolica Francji",
         prompt="Podaj stolicę Francji. Format: `Stolica: <nazwa>`.",
         max_tokens=150, evaluator=kw([("Paryż", ["paryż", "paryz", "paris"])]),
         expect="Stolica: Paryż."),
    Task(key="basic-planety", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: planety Układu Słonecznego",
         prompt=("Wymień planety Układu Słonecznego w kolejności od Słońca, oddzielając przecinkami "
                 "(bez Plutona). Format: `Planety: A, B, ...`."),
         max_tokens=200,
         evaluator=kw([("Merkury", ["merkury", "mercury"]), ("Wenus", ["wenus", "venus"]), ("Ziemia", ["ziemia", "earth"]),
                       ("Mars", ["mars"]), ("Jowisz", ["jowisz", "jupiter"]), ("Saturn", ["saturn"]),
                       ("Uran", ["uran", "uranus"]), ("Neptun", ["neptun", "neptune"])]),
         expect="Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun."),
    Task(key="basic-pierwiastek-h2o", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: wzór chemiczny",
         prompt="Podaj wzór chemiczny wody i masę cząsteczkową (H=1, O=16). Format: `Wzór: X, Masa: Y u`.",
         max_tokens=150, evaluator=lambda t, _=(""): _h2o(t), expect="Wzór: H₂O, Masa: 18 u."),
    Task(key="basic-jednostki", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: przeliczniki podstawowe",
         prompt=("Podaj: ile metrów ma kilometr, ile sekund ma godzina, ile bajtów ma kilobajt (KB). "
                 "Format: `1) X, 2) Y, 3) Z`."),
         max_tokens=200, evaluator=lambda t, _=(""): _units(t), expect="1) 1000, 2) 3600, 3) 1000 (lub 1024 w KiB)."),
    Task(key="basic-html", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: HTML — podstawy",
         prompt=("Co robi znacznik `<head>` w HTML i czym różni się od `<header>`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("meta", ["meta", "metadan", "tytuł", "tytul", "style", "skrypt", "nie wyświetla"]),
                                       ("header", ["sekcj", "nagłówek", "naglowek", "treści", "tresci", "widoczn"])]),
         expect="<head> zawiera metadane (tytuł, style, skrypty) niewidoczne w treści; <header> to widoczny "
                "nagłówek sekcji/strony."),
    # ----------------------------------------------------------- matematyka
    Task(key="basic-dodawanie", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: dodawanie",
         prompt="Ile to 17 + 26? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(43, 1e-9, ["wynik", "43"]), expect="Wynik: 43."),
    Task(key="basic-mnozenie", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: mnożenie",
         prompt="Ile to 12 × 12? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(144, 1e-9, ["wynik", "144"]), expect="Wynik: 144."),
    Task(key="basic-procent", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: procent z liczby",
         prompt="Ile to 15% z 200? Format: `Wynik: <liczba>`.",
         max_tokens=150, evaluator=has_num(30, 1e-9, ["wynik", "30"]), expect="Wynik: 30."),
    Task(key="basic-pole-kola", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: pole koła",
         prompt="Koło o promieniu 3. Podaj pole (π ≈ 3,14). Format: `Pole: <liczba>`.",
         max_tokens=150, evaluator=lambda t, _=(""): _circle(t), expect="Pole: 28,26 (πr²)."),
    Task(key="basic-srednia", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: średnia",
         prompt="Średnia z liczb 2, 4, 6, 8. Format: `Średnia: <liczba>`.",
         max_tokens=150, evaluator=has_num(5, 1e-9, ["średnia", "srednia", "5"]), expect="Średnia: 5."),
    Task(key="basic-ulamek", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: ułamek",
         prompt="Ile to 3/4 + 1/8? Podaj ułamek nieskracalny. Format: `Wynik: <ułamek>`.",
         max_tokens=150, evaluator=kw([("7/8", ["7/8", "0.875", "0,875"])]), expect="Wynik: 7/8."),
    # ------------------------------------------------------------- logika
    Task(key="basic-koty-ogon", domain="logika", difficulty=1, lang="pl", title="Logika: prosta dedukcja",
         prompt=("Wszystkie koty mają ogony. Filemon jest kotem. Czy Filemon ma ogon? Odpowiedz `Tak` lub `Nie` "
                 "i podaj jedno zdanie uzasadnienia."),
         max_tokens=200, evaluator=kw([("tak", ["tak", "yes"]), ("uzasadnienie", ["kot", "filemon", "wniosk", "sylogizm"])]),
         expect="Tak — Filemon jest kotem, a wszystkie koty mają ogony."),
    Task(key="basic-sortowanie", domain="logika", difficulty=1, lang="pl", title="Logika: uporządkuj liczby",
         prompt="Uporządkuj rosnąco: 9, 2, 14, 7, 3. Format: `Kolejność: A, B, C, D, E`.",
         max_tokens=150, evaluator=kw([("2", ["2, 3", "2,3", "2 3"]), ("14", ["14"])]),
         expect="Kolejność: 2, 3, 7, 9, 14."),
    # --------------------------------------------------------- programowanie
    Task(key="basic-fizzbuzz-slownie", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: FizzBuzz słownie",
         prompt=("Czym jest FizzBuzz i jaka liczba zastępowana jest słowem `Fizz`? Dwa zdania."),
         max_tokens=250, evaluator=kw([("podzielność 3", ["przez 3", "trzy", "wielokrotność 3", "wielokrotnosci 3"]),
                                       ("podzielność 5", ["przez 5", "pięć", "piec", "pię", "wielokrotność 5"]),
                                       ("15", ["15", "obydw", "oba", "fizzbuzz"])]),
         expect="FizzBuzz to zadanie: dla liczb podzielnych przez 3 wypisz Fizz, dla podzielnych przez 5 wypisz Buzz, "
                "a dla podzielnych i przez 3, i przez 5 (czyli przez 15) wypisz FizzBuzz. Słowo Fizz zastępuje "
                "liczby podzielne przez 3."),
    Task(key="basic-zmienne", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: zmienna vs stała",
         prompt="Czym różni się zmienna (`let`/`var`) od stałej (`const`) w JavaScript? Jedno zdanie.",
         max_tokens=200, evaluator=kw([("przypisanie", ["przypis", "nie można", "nie mozna", "zmieni", "reassign"]),
                                        ("referencja", ["referencj", "obiekt", "mutac", "zawartość", "zawartosc"])]),
         expect="`const` nie pozwala ponownie przypisać wiązania, ale obiekt pod referencją wciąż można mutować; "
                "`let`/`var` można przypisać ponownie."),
    Task(key="basic-http-get", domain="programowanie", difficulty=1, lang="pl", title="Programowanie: GET vs POST",
         prompt="Czym różni się GET od POST w HTTP? Podaj dwie różnice (jedna na linię).",
         max_tokens=450, evaluator=kw([("parametry w url", ["url", "query", "parametr"]),
                                        ("ciało/bezpieczeństwo", ["ciało", "cialo", "body", "idempot", "cache", "widoczn"])]),
         expect="GET: parametry w URL, idempotentny, może być cache'owany. POST: dane w ciele, zwykle nieidempotentny, "
                "przeznaczony do tworzenia/zmiany."),
    Task(key="basic-git-init", domain="git", difficulty=1, lang="pl", title="Git: inicjalizacja (banalne)",
         prompt=("Podaj trzy polecenia: inicjalizacja repozytorium, dodanie wszystkich plików, pierwszy commit "
                 "z komunikatem `init`. W ```bash."),
         max_tokens=200, evaluator=git_required_actions(kw([("init", ["git init"]), ("add", ["git add"]), ("commit", ["git commit"])]), "init"),
         expect="git init; git add .; git commit -m init"),
    # -------------------------------------------------------------- shell
    Task(key="basic-ls-find", domain="linux", difficulty=1, lang="pl", title="Linux: podstawowe polecenia",
         prompt=("Podaj polecenie: (1) wyświetl zawartość katalogu z rozmiarami, (2) zmień katalog na wyżej, "
                 "(3) wyświetl zawartość pliku `log.txt` w całości. Trzy linie w ```bash."),
         max_tokens=200, evaluator=kw([("ls -la", ["ls -la", "ls -l", "ll"]), ("cd ..", ["cd .."]),
                                        ("cat", ["cat", "less", "more"])]),
         expect="ls -la\ncd ..\ncat log.txt"),
    # ---------------------------------------------------------------- LLM
    Task(key="basic-llm-definicja", domain="llm", difficulty=1, lang="pl", title="LLM: co to jest",
         prompt=("Czym jest LLM (large language model)? Wyjaśnij w jednym-dwóch zdaniach, jak się go trenuje "
                 "(następny token)."),
         max_tokens=250, evaluator=kw([("duży model", ["duż", "duz", "milion", "miliard", "parametr"]),
                                        ("następny token", ["następn", "nastepn", "kolejn", "przewiduj", "predykcj", "probabilist"])]),
         expect="Duży model językowy: sieć neuronowa (transformer) z wieloma parametrami, trenowana na "
                "przewidywanie kolejnego tokenu w tekście."),
    Task(key="basic-token", domain="llm", difficulty=1, lang="pl", title="LLM: token — banalne",
         prompt="Czym jest token w LLM? Jedno zdanie z przykładem.",
         max_tokens=200, evaluator=kw([("fragment", ["fragment", "część", "czesc", "podjednostk", "słowo", "slowo"]),
                                        ("przykład", ["przykład", "przyklad", "np.", "the", "jeden token"])]),
         expect="Token to fragment tekstu (słowo lub część słowa), np. „programowanie” może być 2-3 tokenami."),
    # ---------------------------------------------------------------- regex
    Task(key="basic-regex-cyfry", domain="regex", difficulty=1, lang="pl", title="Regex: tylko cyfry (banalne)",
         prompt="Napisz regex dopasowujący wyłącznie ciąg cyfr (co najmniej jedna). Zwróć wzorzec w ```regex.",
         max_tokens=150, evaluator=lambda t, _=(""): _digits(t), expect=r"^\d+$"),
    Task(key="basic-regex-kropka", domain="regex", difficulty=1, lang="pl", title="Regex: co robi kropka",
         prompt="Co dopasowuje `.` w regexie i jak dopasować literalną kropkę? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("dowolny znak", ["dowoln", "any", "jeden znak", "znak (z wyjątkiem", "poza nowa"]),
                                        ("escape", ["\\.", "escape", "backslash", "\\."])]),
         expect="`.` dopasowuje dowolny znak poza nową linią; literalną kropkę zapisujemy `\\.`."),
    # ----------------------------------------------------------------- git
    Task(key="basic-git-status", domain="git", difficulty=1, lang="pl", title="Git: status (banalne)",
         prompt="Czym różni się `git status` od `git log --oneline`? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("status", ["stan", "zmian", "robocz", "niezacommit", "staged"]),
                                        ("log", ["histori", "commit", "commity"])]),
         expect="`git status` pokazuje stan katalogu roboczego i indeksu (co zmienione/niezacommitowane); "
                "`git log --oneline` to historia commitów w skróconej formie."),
    # ---------------------------------------------------------------- JS
    Task(key="basic-js-typy", domain="javascript", difficulty=1, lang="pl", title="JS: typy (banalne)",
         prompt="Podaj typ `typeof` dla: `42`, `'abc'`, `true`, `undefined`, `null`. Format: `42: X, 'abc': Y, ...`.",
         max_tokens=200, evaluator=lambda t, _=(""): _typeof(t),
         expect="42: number, 'abc': string, true: boolean, undefined: undefined, null: object (historyczny błąd JS)."),
    # ------------------------------------------------------------ statystyka
    Task(key="basic-mediana-3", domain="statystyka", difficulty=1, lang="pl", title="Statystyka: mediana (banalne)",
         # 4 elementy, nie 3: przy nieparzystej liczbie elementów mediana ZAWSZE jest jedną
         # z liczb podanych w treści, więc odpowiedź byłaby widoczna bez liczenia.
         prompt="Mediana zbioru 2, 5, 9, 14 wynosi? Format: `Mediana: <liczba>`.",
         max_tokens=150, evaluator=has_num(7, 1e-9, ["mediana", "7"]), expect="Mediana: 7."),
    Task(key="basic-prawd-kostka", domain="prawdopodobienstwo", difficulty=1, lang="pl", title="Prawdopodobieństwo: kostka (banalne)",
         prompt="Prawdopodobieństwo wyrzucenia szóstki na kostce? Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`.",
         max_tokens=150, evaluator=lambda t, _=(""): _fraction_and_percent(t), expect="P = 1/6 ≈ 16,7%."),
    # --------------------------------------------------------------- fizyka
    Task(key="basic-fiz-jednostka-sily", domain="fizyka", difficulty=1, lang="pl", title="Fizyka: jednostki (banalne)",
         prompt="Podaj jednostkę SI siły, energii i mocy (trzy nazwy). Format: `Siła: X, Energia: Y, Moc: Z`.",
         max_tokens=200, evaluator=kw([("niuton", ["niuton", "newton"]), ("dżul", ["dżul", "dzul", "joule"]),
                                        ("wat", ["wat", "watt"])]),
         expect="Siła: niuton (N), Energia: dżul (J), Moc: wat (W)."),
]


def _circle(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"28[.,]2[0-9]", body) or _re.search(r"\b28\b", body):
        return 1.0, "≈28,26"
    if _re.search(r"28[.,]3", body):
        return 0.5, "28,3 — zaokrąglenie π do 3,14 daje 28,26"
    return 0.0, f"oczekiwano 28,26, jest {body[:70]!r}"


def _h2o(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"wzór H2O": ("h2o" in body.replace("₂", "2") or "h₂o" in body), "masa 18": "18" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _units(text: str) -> tuple[float, str]:
    body = (text or "")
    checks = {"1000": "1000" in body or "1 000" in body, "3600": "3600" in body or "3 600" in body,
              "bajty": "1024" in body or "1000" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


def _digits(text: str) -> tuple[float, str]:
    import re as _re
    from ..util import extract_code

    pattern = (extract_code(text or "", ("regex", "re")) or "").strip().splitlines()
    pat = (pattern[0] if pattern else (text or "")).strip().strip("`'\"")
    if not pat:
        return 0.0, "brak wzorca"
    # Sama odpowiedź „123” (albo dowolny ciąg cyfr) kompiluje się jako regex i formalnie
    # „pasuje do cyfr” — ale to nie jest WZORZEC, tylko liczba. Wzorzec musi cokolwiek
    # znaczyć: klasę znaków, kwantyfikator, kotwicę albo grupę.
    if not _re.search(r"[\\^$.*+?(){}\[\]|]", pat):
        return 0.0, f"to nie wzorzec, tylko literalny tekst: {pat[:30]!r}"
    try:
        rx = _re.compile(pat)
    except _re.error as exc:
        return 0.0, f"nie kompiluje: {exc}"
    except RecursionError:
        # Regex z setkami niezamkniętych grup wywala parser CPythona. To WINA
        # ODPOWIEDZI, nie środowiska — wcześniej `RecursionError` leciał wyżej,
        # `_evaluate` opakowywał go w `INFRASTRUKTURA`, a zadanie trafiało do
        # „pominiętych” i WYPADAŁO z mianownika. Model sypiący 900 nawiasami
        # zamiast 0 dostawał zadanie nieocenione.
        return 0.0, "wzorzec zbyt głęboko zagnieżdżony (parser padł)"
    ok = bool(rx.search("12345")) and not rx.search("abc") and not rx.search("12a")
    return (1.0 if ok else 0.0), ("ok" if ok else "wzorzec nie spełnia kryteriów (cyfry tak, litery nie)")


def _fraction_and_percent(text: str) -> tuple[float, str]:
    """Ułamek i procent niezależnie + spójność (F0434, P=1/6).

    Dawny kw-OR zaliczał '1/6, czyli 50%'. Obie reprezentacje dają 1.0,
    jedna poprawna przy braku drugiej 0.5, jawny konflikt 0.0.
    """
    import re as _re

    from ..util import has_asserted_fraction, has_asserted_number, is_global_flip
    from ._ext import _has_asserted_equivalent_fraction

    body = text or ""
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if is_global_flip(body):
        return 0.0, "odwrócona konkluzja"
    frac_ok, frac_bad = False, False
    for m in _re.finditer(r"(?<![\d/+-])(\d{1,18})\s*/\s*(\d{1,18})(?![\d/])", body):
        num, den = int(m.group(1)), int(m.group(2))
        if den == 0 or not has_asserted_fraction(body, f"{num}/{den}"):
            continue
        if abs(num / den - 1 / 6) <= 1e-9:
            frac_ok = True
        else:
            frac_bad = True
    if not frac_ok:
        # dziesiętna postać ułamka (0,167) zamiast zapisu a/b — tylko
        # pozytywnie (gołe decimale w rachunkach nie są zarzutem)
        for m in _re.finditer(r"(?<![\d.,])(\d+[.,]\d+)(?![\d.,])", body):
            try:
                val = float(m.group(1).replace(",", "."))
            except ValueError:
                continue
            if abs(val - 1 / 6) <= 5e-4 and has_asserted_number(body, val, 1e-9):
                frac_ok = True
                break
    pct_ok, pct_bad = False, False
    for m in _re.finditer(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*%(?![\d%])", body):
        try:
            val = float(m.group(1).replace(",", "."))
        except ValueError:
            continue
        if not has_asserted_number(body, val, 1e-9):
            continue
        if abs(val - 100 / 6) <= 0.1:
            pct_ok = True
        else:
            pct_bad = True
    if frac_ok and pct_ok:
        return 1.0, "ułamek i procent zgodne"
    if (frac_ok and pct_bad) or (pct_ok and frac_bad):
        return 0.0, "sprzeczne reprezentacje ułamka i procentu"
    if frac_ok or pct_ok:
        return 0.5, "tylko jedna poprawna reprezentacja"
    return 0.0, "brak poprawnego ułamka i procentu"


def _typeof(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"number": "number" in body, "string": "string" in body, "boolean": "boolean" in body,
              "undefined": "undefined" in body, "object": "object" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

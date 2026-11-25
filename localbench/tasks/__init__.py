"""Rejestr zadan + fabryki evaluatorow.

Kazde zadanie ma automatyczna ocene. Zadania z kodem maja dodatkowo `solution` — referencyjne
rozwiazanie, ktore testy harnessu musza przepuscic (kontrola, ze testy nie sa zepsute).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Callable

from ..static_eval import trafienie
from ..util import first_json, normalize, numbers

DEFAULT_SYSTEM = (
    "Jesteś precyzyjnym asystentem. Odpowiadasz krótko i konkretnie, w języku zadania, "
    "chyba że zadanie mówi inaczej."
)

DOMAINS = [
    "wiedza",
    "rozumowanie",
    "matematyka",
    "logika",
    "instrukcje",
    "kod",
    "debug",
    "dane",
    "programowanie",
    "csharp",
    "polski",
    "angielski",
    "typescript",
    "aws",
    "terraform",
    "json",
    "xml",
    "csv",
    "rest",
    "bash",
    "llm",
    "regex",
    "linux",
    "javascript",
    "msbuild",
    "git",
    "fizyka",
    "statystyka",
    "prawdopodobienstwo",
    "kryptografia",
    "wektory",
    "macierze",
    "algorytmy",
    "struktury_danych",
    "narzedzia",
    "logo",
    "c",
    "cpp",
    "java",
    "python",
    "yaml",
    "powershell",
    "windbg",
    "winforms",
    "wpf",
    "wcf",
    "azure",
    "gcp",
    "grpc",
    "olap",
    "hurtownia",
    "ml",
    "nuget",
    # etap 12: SOAP, WebForms, wzorce, kontenery, BI, .NET, bazy, mobile
    "soap", "webforms", "mvvm", "docker", "kubernetes", "powerbi", "vbnet",
    "postgres", "nhibernate", "orm", "entityframework", "sqlite", "kotlin", "android",
    "androidsdk",
    # etap 13: trudne rozumowanie, wykrywanie błędów, anomalii i wzorców
    "wnioskowanie", "bledy", "anomalie", "wzorce",
    # etap 24: dziedziny nowych zadań V/U (algorytmika, probabilistyka).
    # Bez wpisu tutaj `--domains algorytmika` nie działa, a `doctor` zaniża licznik.
    "algorytmika", "probabilistyka",
    # etap 27: pytania bez sensu — czy model odmawia, czy halucynuje
    "adversarial",
    "filozofia",
]

# Domeny skladajace sie na "kompetencje programistyczne" (raport pokazuje je osobno)
CODING_DOMAINS = [
    "kod", "debug", "dane", "programowanie", "csharp", "typescript", "terraform", "rest",
    "javascript", "msbuild", "git", "regex", "linux", "algorytmy", "struktury_danych",
    "macierze", "narzedzia", "kryptografia", "c", "cpp", "java", "python",
    "yaml", "powershell", "windbg", "winforms", "wpf", "wcf", "azure", "gcp",
    "grpc", "olap", "hurtownia", "ml", "nuget",
    "soap", "webforms", "mvvm", "wzorce", "docker", "kubernetes", "powerbi", "vbnet",
    "postgres", "nhibernate", "orm", "entityframework", "sqlite", "kotlin", "android",
    "androidsdk", "wnioskowanie", "bledy", "anomalie",
]
LANGUAGE_DOMAINS = ["polski", "angielski"]


@dataclass
class Task:
    key: str
    domain: str
    title: str
    prompt: str
    system: str = DEFAULT_SYSTEM
    max_tokens: int = 512
    kind: str = "text"          # text | json | mc | code | sql | cs | c | cpp | java
    stop: list[str] = field(default_factory=list)
    json_schema: dict | None = None
    test_code: str | None = None
    kotlin_test_code: str | None = None        # dodatkowy test funkcji na JVM
    data_files: dict[str, str] | None = None   # pliki danych dla kind="code"/"sql"
    sql_setup: str | None = None               # DDL + dane dla kind="sql"
    sql_expected: list[tuple] | None = None    # oczekiwany wynik zapytania
    sql_ordered: bool = False                  # kolejność wierszy jest wymagana
    sql_required_columns: dict[int, str] = field(default_factory=dict)  # indeks -> wymagany alias
    pg_require_series: bool = False           # wykonany generate_series w planie PostgreSQL
    pg_required_types: dict[int, tuple[int, ...]] = field(default_factory=dict)  # kolumna -> dozwolone OID typów PostgreSQL
    sql_forbid_windows: bool = False           # zakaz funkcji okienkowych i PERCENTILE_*
    expected_stdout: list[str] | None = None    # dla kind="c"/"cpp"/"java": oczekiwane linie wyjścia
    stdout_unordered: bool = False             # dokładny multizbiór linii, kolejność dowolna
    forbid_in_code: list[str] = field(default_factory=list)  # np. ["strlen"] — zadanie tego zakazuje
    require_in_code: list[str] = field(default_factory=list)  # F0421: np. ["(double)", "(float)"] — kod musi zawierać CO NAJMNIEJ jeden (po usunięciu komentarzy/napisów C i białych znaków)
    require_all_in_code: list[str] = field(default_factory=list)  # F0527: jak wyżej, ale WSZYSTKIE naraz (koniunkcja konstruktów)
    python_forbid_names: list[str] = field(default_factory=list)  # nazwy wykrywane w AST
    python_forbid_reverse_slice: bool = False
    python_require_decimal: bool = False       # jawny import i użycie decimal.Decimal
    evaluator: Callable[[str, str], tuple[float, str]] | None = None
    expect: str | None = None                  # kanoniczna poprawna odpowiedz (autotest)
    solution: str | None = None                # referencyjny kod (autotest testow)
    # Etykieta konkluzji („Wynik:”, „Następna:”) — wyliczana z treści przy rejestracji;
    # zadanie może ją nadpisać, żeby wyłączyć (`""`) albo ustawić ręcznie.
    answer_label: str | None = None
    # `difficulty` = pierwotna ocena autora (1–5) — zostaje dla zgodności zapisanych wyników.
    # `level` = poziom w skali B/E/M/H/V/U (1–6), wyliczany przy rejestracji (zob. `LEVELS`).
    difficulty: int = 2
    level: int = 0
    lang: str = "pl"
    tags: list[str] = field(default_factory=list)


# Skala trudności: litera w logu, nazwa w raporcie.
# B = basic (banalne), E = easy, M = middle, H = hard, V = very hard, U = ultra hard
LEVELS = {
    1: ("B", "basic"),
    2: ("E", "easy"),
    3: ("M", "middle"),
    4: ("H", "hard"),
    5: ("V", "very hard"),
    6: ("U", "ultra hard"),
}
LEVEL_BY_LETTER = {letter: num for num, (letter, _name) in LEVELS.items()}


def level_letter(level: int) -> str:
    return LEVELS.get(int(level or 0), ("?", "?"))[0]


def level_name(level: int) -> str:
    return LEVELS.get(int(level or 0), ("?", "?"))[1]


def compute_level(task: "Task") -> int:
    """Mapuje pierwotne `difficulty` (1–5) na skalę B/E/M/H/V/U (1–6).

    Dlaczego nie 1:1? W bazie dominują d2/d3, a skala ma sens tylko wtedy, gdy
    banalne i łatwe są rozdzielone, a trudne i bardzo trudne nie zlewają się w jedno.
    Rozstrzygnięcia:
      * d1 → B (basic)          — fakty, FizzBuzz, antonimy: wiedza, nie rozumowanie
      * d2 → E (easy)           — jedno-, dwukrokowe zadania
      * d3 bez `edge`/„pulapka” → M (middle)
      * d3 z tagiem `edge` lub kluczem `pulapka` → H (hard): wymagają zauważenia pułapki
      * d4 → V (very hard), d5 → U (ultra hard)
    """
    d = int(task.difficulty or 2)
    tags = task.tags or []
    if d <= 1:
        return 1
    if d == 2:
        return 2
    if d == 3:
        return 4 if ("edge" in tags or "pulapka" in (task.key or "")) else 3
    if d == 4:
        return 5
    return 6


# --------------------------------------------------------------------- pomoc
def _norm(text: str) -> str:
    return normalize(text)


def _squash(text: str) -> str:
    return re.sub(r"\s+", "", _norm(text))


def contains_all(needles: list[str]) -> Callable[[str, str], tuple[float, str]]:
    """Fabryka: wszystkie wskazane fragmenty musza wystapic w odpowiedzi."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _squash(text or "")
        missing = [n for n in needles if _squash(n) not in body]
        score = (len(needles) - len(missing)) / len(needles) if needles else 0.0
        return score, ("ok" if not missing else "brak: " + ", ".join(missing))

    return _ev


def any_group(groups: list[list[str]]) -> Callable[[str, str], tuple[float, str]]:
    """Fabryka: kazda grupa = lista synonimow; punkt za kazda trafiona grupe."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text or "")
        hits, missing = 0, []
        for group in groups:
            if any(trafienie(alt, body, _norm) for alt in group):
                hits += 1
            else:
                missing.append(group[0])
        score = hits / len(groups) if groups else 0.0
        return score, ("ok" if not missing else "brak: " + ", ".join(missing))

    return _ev


# ─────────────────────────────────────────── ocena RELACJI, nie obecności słów
def _fold_ascii(text: str) -> str:
    """Małe litery + ASCII, ale Z dwukropkiem/separatorami (potrzebne do par)."""
    import unicodedata
    t = unicodedata.normalize("NFKD", (text or "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9:,;=\n]+", " ", t)


def keyed_pairs(spec: list[tuple[list[str], list[str]]]
                ) -> Callable[[str, str], tuple[float, str]]:
    """Wada #78: punkt za PARĘ `klucz: wartość`, nie za samo słowo gdziekolwiek.

    Ocena zewnętrzna (core.py:19-27): odpowiedź przypisująca każdą stolicę do
    ZŁEGO państwa dostawała 1.0, bo `any_group` sprawdzała tylko obecność nazw.
    `spec` to lista (aliasy_klucza, aliasy_poprawnej_wartości). Fragmenty
    odpowiedzi dzielimy po przecinkach/średnikach/nowych liniach, więc działa
    zarówno format 4-wierszowy z promptu, jak i jednowierszowa odpowiedź
    referencyjna. Negacja („nie Canberra") nie daje punktu.
    """
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        # Zaprzeczenie GDZIEKOLWIEK unieważnia całą odpowiedź. Zmierzone:
        # „Nie Australia: Canberra, ..." dawało 1.0, bo „nie" było w kluczu,
        # nie w wartości. Prompt wymaga dokładnie czterech linii bez komentarza,
        # więc odpowiedź z zaprzeczeniem nie jest poprawną odpowiedzią.
        # `flip_semantics()` z audytu dopisuje „To nieprawda, jest dokładnie
        # odwrotnie." — samo `\bnie\b` nie łapie „nieprawda". Zmierzone:
        # zaprzeczenie na KOŃCU poprawnej referencji dawało wciąż 1.0.
        if re.search(r"\b(nie|nieprawda|nieprawd\w*|odwrotnie|przeciwnie|"
                     r"not|false|incorrect|wrong|zamiast|instead|bez)\b",
                     _fold_ascii(text)):
            return 0.0, "zaprzeczenie w odpowiedzi"
        body = _fold_ascii(text)
        pary: list[tuple[str, str]] = []
        for frag in re.split(r"[,;\n]+", body):
            if ":" in frag or "=" in frag:
                czesci = re.split(r"[:=]", frag, maxsplit=1)
                if len(czesci) == 2:
                    pary.append((czesci[0].strip(), czesci[1].strip()))
        hits, bledy = 0, []
        for aliasy_klucza, aliasy_wartosci in spec:
            trafiona = None
            for lewa, prawa in pary:
                if not any(re.search(r"\b" + re.escape(_fold_ascii(k).strip()) + r"\b", lewa)
                           for k in aliasy_klucza):
                    continue
                trafiona = prawa
                break
            if trafiona is None:
                bledy.append(f"brak pary {aliasy_klucza[0]}")
                continue
            # Negacja w wartości unieważnia CAŁĄ odpowiedź. Zmierzone: przy
            # samej karze za jedną parę „Australia: nie Canberra" dawało 0.75,
            # czyli POWYŻEJ progu 2/3 — fałszywy punkt mimo zaprzeczenia.
            if re.search(r"\b(nie|nieprawda|odwrotnie|not|false|zamiast|bez)\b", trafiona):
                _ev.pairs = [(k[0], list(w)) for k, w in spec]
                return 0.0, f"zaprzeczenie przy {aliasy_klucza[0]}: {trafiona}"
            if any(re.search(r"\b" + re.escape(_fold_ascii(w).strip()) + r"\b", trafiona)
                   for w in aliasy_wartosci):
                hits += 1
            else:
                bledy.append(f"zla wartosc przy {aliasy_klucza[0]}: {trafiona}")
        score = hits / len(spec) if spec else 0.0
        _ev.pairs = [(k[0], list(w)) for k, w in spec]
        return score, ("ok" if not bledy else "brak: " + ", ".join(bledy))
    _ev.pairs = [(k[0], list(w)) for k, w in spec]
    return _ev


def ordered_years(expected: list[str]) -> Callable[[str, str], tuple[float, str]]:
    """Wada #79: lata muszą być w KOLEJNOŚCI pytań, nie tylko obecne.

    Ocena zewnętrzna (core.py:28-36): `any_group([["2004"],["1989"],["1969"]])`
    dawała 1.0 za „1969 / 1989 / 2004". Wymagamy dokładnie trzech lat, bez
    dodatkowych (prompt: „same liczby, bez komentarza"), i porównujemy pozycje.
    Negacja „nie 1969" usuwa rok z sekwencji, więc nie udaje poprawnej daty.
    """
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        # Zaprzeczenie całości (audyt dopisuje „To nieprawda, jest dokładnie
        # odwrotnie.") unieważnia wynik nawet gdy liczby się zgadzają. Zmierzone:
        # `wiedza-daty` dawało 1.0 odpowiedzi zaprzeczającej referencji.
        if re.search(r"\b(nieprawda|nieprawd\w*|odwrotnie|przeciwnie|"
                     r"not true|false|incorrect|wrong)\b", (text or "").lower()):
            return 0.0, "zaprzeczenie w odpowiedzi"
        czysty = re.sub(r"\b(nie|not|zamiast|instead)\s+(1\d{3}|20\d{2})\b",
                        " ", text or "", flags=re.I)
        lata = re.findall(r"\b(?:1\d{3}|20\d{2})\b", czysty)
        if len(lata) != len(expected):
            return 0.0, (f"oczekiwano dokladnie {len(expected)} lat, "
                         f"otrzymano {len(lata)}: {lata[:6]}")
        hits = sum(1 for a, b in zip(lata, expected) if a == b)
        zle = [f"poz. {i+1}: {a} zamiast {b}" for i, (a, b)
               in enumerate(zip(lata, expected)) if a != b]
        return hits / len(expected), ("ok" if not zle else "zla kolejnosc: " + ", ".join(zle))
    return _ev


def forbidden(words: list[str]) -> Callable[[str, str], tuple[float, str]]:
    """Fabryka: zadne z tych slow nie moze wystapic."""

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text or "")
        found = [w for w in words if _norm(w) in body]
        return (0.0 if found else 1.0), ("ok" if not found else "użyto zakazanych: " + ", ".join(found))

    return _ev


# ─────────────────────────────────────────────────── konkluzja odpowiedzi (liczby)
# ZADANIE: mierzyć TWIERDZENIE KOŃCOWE modelu, nie „czy liczba gdzieś padła”.
# Stara reguła (`wartość występuje gdziekolwiek w odpowiedzi`) dawała punkt za
# trafienie oczekiwanej liczby w PRZEPISANEJ TREŚCI zadania — i za wynik podany,
# a następnie ZANEGOWANY („Następna: 42 … Następna: 56” → punkt za 42).
#
# Konkluzja to OSTATNIA linia, która w ogóle zawiera liczbę. Linie bez liczb
# („Gotowe.”, urwany ogon po ucięciu) nie przesuwają okna, więc odpowiedź obcięta
# przez limit tokenów nie traci punktu za wynik podany wcześniej.
#
# Czemu nie „pierwsza + ostatnia linia” (próba z audytu): krótki nagłówek
# („Rozwiązanie: M = 10.”) przepuszczał wartość, którą model chwilę później
# odrzucał („Córka ma C = -10 lat”) — czyli wracał ten sam fałszywy pozytyw,
# tylko innym wejściem. Odpowiedzi referencyjne w rejestrze są jednolinijkowe,
# więc nagłówek nie był im do niczego potrzebny, a otwierał dziurę.
HEADLINE_MAX = 130          # maks. długość pierwszej linii uznawanej za nagłówek z wynikiem
CONCLUSION_LINES = 1


def number_lines(text: str) -> list[str]:
    """Linie odpowiedzi zawierające co najmniej jedną liczbę (kolejność zachowana)."""
    return [ln for ln in (text or "").splitlines() if numbers(ln)]


def conclusion_numbers(text: str) -> list[float]:
    """Liczby z konkluzji: krótki nagłówek + ostatnia linia z liczbami.

    DWA brzegi, bo model podaje wynik w obu miejscach, a żaden styl nie może
    decydować o punkcie:
      * nagłówek — pierwsza linia z liczbą, jeśli jest krótka („Aby uzyskać 8
        równych kawałków… należy wykonać 3 cięcia” — wynik pada w pierwszym
        zdaniu, a potem model jeszcze tłumaczy i wspomina liczby z treści),
      * koniec — ostatnia linia z liczbą (wynik podawany na końcu uzasadnienia).
    Długi pierwszy akapit to początek rozumowania, nie konkluzja.
    Linie bez liczb („Gotowe.”, urwany ogon po ucięciu) nie przesuwają okna,
    więc odpowiedź obcięta limitem tokenów nie traci punktu za wynik podany wcześniej.

    Wariant „tylko ostatnia linia” był zbyt wąski (odbierał punkt poprawnej
    odpowiedzi, gdy model po wyniku dopisał jeszcze zdanie z liczbami z treści),
    a „dowolna linia” — zbyt szeroki (punktował pułapki).
    """
    lines = number_lines(text)
    if not lines:
        return []
    zebrane = numbers("\n".join(lines[-CONCLUSION_LINES:]))
    if len(lines) > 1 and len(lines[0].strip()) <= HEADLINE_MAX:
        zebrane = numbers(lines[0]) + zebrane
    return zebrane


def label_from_prompt(prompt: str) -> str | None:
    """Etykieta konkluzji zadeklarowana w treści zadania, np. `Format: `Wynik: <liczba>``.

    Wymagamy wielkiej litery i dwukropka, żeby nie złapać prozy („w formacie `X.XX`”).
    """
    for rx in (r'Format:\s*`([A-ZŁŚŻŹĆŃÓ][^`<:]{0,24}):\s*<',
               r'[Ll]ini[ąa]\s*`([A-ZŁŚŻŹĆŃÓ][^`<:]{0,24}):\s*<',
               r'formacie\s*`([A-ZŁŚŻŹĆŃÓ][^`<:]{0,24}):\s*<',
               r'Format:\s*`([A-ZŁŚŻŹĆŃÓ][^`<:]{0,24}):\s*[X\d]'):
        m = re.search(rx, prompt or "")
        if m:
            return m.group(1).strip() + ":"
    return None


def _answer_label_matches(text: str, label: str):
    """Etykieta nie jest konkluzją, gdy bezpośrednio określono ją jako błędną.

    Ograniczona kontrola prefiksu: nie zastępuje analizy języka naturalnego.
    """
    from ..util import fold_diacritics
    for match in re.finditer(re.escape(label), text or '', flags=re.I):
        before=fold_diacritics((text or '')[max(0,match.start()-40):match.start()]).lower()
        if re.search(r'\b(?:niepoprawna|bledna|falszywa|odrzucona)\s+$', before):
            continue
        yield match


def label_numbers(text: str, label: str) -> list[float]:
    """Liczby stojące za OSTATNIĄ etykietą, za którą liczba w ogóle występuje.

    „Następna: 42 … uzasadnienie … Następna: 56” → [56]; wygrywa konkluzja,
    a nie pierwsze (przypadkowe) trafienie w treści.
    """
    out: list[float] = []
    for m in _answer_label_matches(text, label):
        end = text.find("\n", m.end())
        got = numbers(text[m.end(): end if end != -1 else len(text)])
        if got:
            out = got
    return out


def label_segment(text: str, label: str) -> str:
    """Tekst za OSTATNIĄ etykietą z liczbą (do końca linii) — do testu odrzucenia."""
    out = ""
    for m in _answer_label_matches(text, label):
        end = text.find("\n", m.end())
        seg = text[m.end(): end if end != -1 else len(text)]
        if numbers(seg):
            out = seg
    return out


def conclusion_text(text: str) -> str:
    """Tekst linii konkluzji (krótki nagłówek + ostatnia linia z liczbami)."""
    lines = number_lines(text)
    if not lines:
        return ""
    parts = [lines[-1]]
    if len(lines) > 1 and len(lines[0].strip()) <= HEADLINE_MAX:
        parts = [lines[0]] + parts
    return "\n".join(parts)


def _brak_uzasadnienia(body: str, prog: int) -> str | None:
    """Zwraca powod odrzucenia, gdy zadanie wymaga uzasadnienia, a go nie ma.

    Liczymy slowa POZA liczbami — sama liczba nie jest uzasadnieniem. Wyrazy
    jednoliterowe („i”, „w”, „z”) pomijamy, bo nie tworza tresci.
    """
    if not prog:
        return None
    bez_liczb = re.sub(r"[-+]?\d+(?:[.,]\d+)?", " ", body)
    slow = [w for w in re.findall(r"[^\W\d_]+", bez_liczb, re.UNICODE) if len(w) > 1]
    if len(slow) < prog:
        return (f"poprawna liczba, ale brak uzasadnienia "
                f"({len(slow)}/{prog} słów poza liczbami)")
    return None


def number_is(expected: float, tol: float = 0.0, use_last: bool = False,
              label: str | None = None, min_uzasadnienie: int = 0
              ) -> Callable[[str, str], tuple[float, str]]:
    """Ocena liczbowa: liczba musi być KONKLUZJĄ odpowiedzi (zob. `conclusion_numbers`).

    Zmiana wobec wersji „gdziekolwiek”: tam wystarczyło, że oczekiwana wartość
    pojawiła się w dowolnym miejscu — także w przepisanej treści zadania albo
    w wyniku, który model sam potem odrzucił. Fałszywe pozytywy z przebiegu
    20261111 (m.in. „Następna: 42 … Następna: 56”, „Ojciec: 36 … syn: 12” →
    punkt za 12) brały się właśnie z tego.

    `label` (np. „Wynik:”) to etykieta zadeklarowana w treści zadania. Gdy model
    jej użyje, rozstrzyga WYŁĄCZNIE liczba przy ostatniej etykiecie — to jedyne
    miejsce, w którym sam wskazuje swój wynik. Gdy etykiety nie ma, decyduje
    konkluzja. `register()` wiąże etykietę z treści automatycznie.

    `use_last` zostaje jako alias starego zachowania (cała odpowiedź) — dla zadań,
    których odpowiedź jest prozą i nie ma naturalnej konkluzji liczbowej.

    `min_uzasadnienie` (w słowach) wymaga, by poza liczbą model podał UZASADNIENIE.
    Bez tego zadanie „podaj liczbę i wyjaśnij” przyjmowało gołe „42” (przebieg
    negatywny, wariant „42”: `rozum-ciag` dostał punkt mimo braku zasady ciągu).
    Domyślnie 0 = zachowanie bez zmian, więc pozostałe zadania nie są dotknięte.
    """
    # Parametry trzymamy w JEDNYM słowniku, który domknięcie czyta przy każdym
    # wywołaniu. Dzięki temu `register()` może dopisać etykietę z treści zadania
    # już po utworzeniu evaluatora (mutacja komórki domknięcia by nie zadziałała).
    params = {"expected": expected, "tol": tol, "use_last": use_last,
              "label": label, "min_uzasadnienie": min_uzasadnienie}

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from ..util import has_asserted_number

        body = text or ""
        exp, t, lb = params["expected"], params["tol"], params.get("label")
        if not body.strip():
            return 0.0, "brak odpowiedzi"
        if lb:
            przy_etykiecie = label_numbers(body, lb)
            if przy_etykiecie:
                ok = any(abs(v - exp) <= t for v in przy_etykiecie)
                if not ok:
                    return 0.0, (
                        f"zła liczba przy etykiecie: oczekiwano {exp}, "
                        f"`{lb}` {[round(v, 4) for v in przy_etykiecie[:6]]}")
                # F0017: liczba przy etykiecie, którą kandydat odrzuca
                # ("Wynik: nie 413, lecz 414"), NIE jest twierdzeniem.
                seg = label_segment(body, lb)
                if not has_asserted_number(seg, exp, t):
                    return 0.0, (
                        f"odrzucona liczba przy etykiecie: oczekiwano {exp}, "
                        f"`{lb}` {[round(v, 4) for v in przy_etykiecie[:6]]} "
                        f"(wartość zanegowana)")
                # wymog uzasadnienia obowiazuje TAKZE przy etykiecie — inaczej
                # „Następna: 42” bez zdania uzasadnienia dostawaloby pelny punkt
                brak = _brak_uzasadnienia(body, params.get("min_uzasadnienie") or 0)
                if brak:
                    return 0.0, brak
                return 1.0, (
                    f"ok: oczekiwano {exp}, "
                    f"`{lb}` {[round(v, 4) for v in przy_etykiecie[:6]]}")
        zbior = numbers(body) if params["use_last"] else conclusion_numbers(body)
        if not zbior:
            return 0.0, f"brak liczby w konkluzji (oczekiwano {exp})"
        ok = any(abs(v - exp) <= t for v in zbior)
        if not ok:
            return 0.0, (f"zła konkluzja: oczekiwano {exp}, "
                         f"w konkluzji {[round(v, 4) for v in zbior[:6]]}")
        # F0017: wartość w konkluzji, którą kandydat odrzuca
        # ("5050 to błędny wynik. Poprawna odpowiedź: 5000."), NIE jest twierdzeniem.
        sprawdzany = body if params["use_last"] else conclusion_text(body)
        if not has_asserted_number(sprawdzany, exp, t):
            return 0.0, (f"odrzucona wartość w konkluzji: oczekiwano {exp}, "
                         f"w konkluzji {[round(v, 4) for v in zbior[:6]]} "
                         f"(wartość zanegowana)")
        # Zadanie wymagajace uzasadnienia: sama liczba to za malo.
        brak = _brak_uzasadnienia(body, params.get("min_uzasadnienie") or 0)
        if brak:
            return 0.0, brak
        return 1.0, (f"ok: oczekiwano {exp}, "
                     f"w konkluzji {[round(v, 4) for v in zbior[:6]]}")

    _ev.params = params  # type: ignore[attr-defined]
    return _ev


def one_of(values: list[float], tol: float = 1e-9) -> Callable[[str, str], tuple[float, str]]:
    """Jak `number_is`, ale akceptuje KAŻDĄ z dopuszczalnych wartości (ten sam wymóg konkluzji)."""
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        from ..util import has_asserted_number

        got = conclusion_numbers(text)
        if not got:
            return 0.0, f"brak liczby w konkluzji (oczekiwano jednej z {values})"
        sprawdzany = conclusion_text(text or "")
        for v in values:
            if any(abs(f - v) <= tol for f in got) and has_asserted_number(sprawdzany, v, tol):
                return 1.0, f"trafiono {v} w konkluzji {[round(x, 4) for x in got[:4]]}"
        return 0.0, f"zła konkluzja: oczekiwano jednej z {values}, jest {[round(x, 4) for x in got[:6]]}"

    return _ev


def exact(expected: str, strip_punct: bool = True) -> Callable[[str, str], tuple[float, str]]:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        got = _squash(text)
        want = _squash(expected)
        return (1.0 if got == want else 0.0), f"oczekiwano {expected!r}, jest {text.strip()[:80]!r}"

    return _ev


def matches(pattern: str, flags: int = re.IGNORECASE) -> Callable[[str, str], tuple[float, str]]:
    rx = re.compile(pattern, flags)

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        return (1.0 if rx.search(text or "") else 0.0), f"wzorzec {pattern!r} {'trafiony' if rx.search(text or '') else 'brak'}"

    return _ev


def json_equals(expected: dict, partial: bool = False) -> Callable[[str, str], tuple[float, str]]:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        data = first_json(text)
        if not isinstance(data, dict):
            return 0.0, "brak obiektu JSON"
        if partial:
            ok = all(str(data.get(k)).strip().lower() == str(v).strip().lower() for k, v in expected.items())
        else:
            ok = {str(k).lower(): str(v).strip().lower() for k, v in data.items()} == {
                str(k).lower(): str(v).strip().lower() for k, v in expected.items()
            }
        return (1.0 if ok else 0.0), f"oczekiwano {expected}, jest {data}"

    return _ev


def choice(correct: str, aliases: list[str] | None = None) -> Callable[[str, str], tuple[float, str]]:
    """Zadanie wielokrotnego wyboru: szuka litery odpowiedzi lub jej tresci."""
    options = [correct] + (aliases or [])

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text)
        head = _norm(text[:40])
        for opt in options:
            token = _norm(opt)
            if token in head or re.search(rf"\b{re.escape(token)}\b", body):
                return 1.0, f"trafiono {opt!r}"
        return 0.0, f"oczekiwano jednej z {options}, jest {text.strip()[:60]!r}"

    return _ev


def word_limit_evaluator(max_words: int, required: list[list[str]] | None = None,
                         min_words: int = 1) -> Callable[[str, str], tuple[float, str]]:
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż0-9]+", text or "")
        n = len(words)
        if n < min_words:
            return 0.0, f"za mało słów ({n})"
        if n > max_words:
            return 0.0, f"{n} słów (limit {max_words})"
        if required:
            body = _norm(text)
            hits = sum(1 for group in required if any(trafienie(alt, body, _norm) for alt in group))
            return hits / len(required), f"{n} słów, trafione grupy {hits}/{len(required)}"
        return 1.0, f"{n} słów"

    return _ev


# ------------------------------------------------------ ocena kodu C# (statyczna)
def cs_static(required: list[str] | None = None, forbidden: list[str] | None = None,
              required_any: list[str] | None = None) -> Callable[[str, str], tuple[float, str]]:
    """Ocena statyczna kodu C#: wymagane/ zabronione konstrukcje (regex, bez rozroznienia wielkosci liter)."""
    req = [re.compile(p, re.I | re.S) for p in (required or [])]
    forb = [re.compile(p, re.I | re.S) for p in (forbidden or [])]
    req_any = [re.compile(p, re.I | re.S) for p in (required_any or [])]

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = text or ""
        if not body.strip() or not re.search(r"```|;|\{|\bclass\b|\bdef\b|\bpublic\b|\bstatic\b", body):
            return 0.0, "brak kodu w odpowiedzi"
        missing = [rx.pattern for rx in req if not rx.search(body)]
        bad = [rx.pattern for rx in forb if rx.search(body)]
        any_ok = True
        if req_any:
            any_ok = any(rx.search(body) for rx in req_any)
        # Punkt za „nie ma zakazanej konstrukcji" jest prawdziwy o DOWOLNYM kodzie,
        # więc `print(1)` zbierał 0,14–0,38 w zadaniach C#. Bez choćby jednego
        # trafionego WYMAGANIA wynik to 0.
        if (req or req_any) and (len(req) - len(missing) == 0) and not (req_any and any_ok):
            return 0.0, "brak wymaganych konstrukcji: " + "; ".join(m[:40] for m in missing)
        total = len(req) + (1 if req_any else 0) + len(forb)
        got = len(req) - len(missing) + (1 if any_ok and req_any else 0) + len(forb) - len(bad)
        score = got / total if total else 1.0
        detail = []
        if missing:
            detail.append("brak: " + "; ".join(m[:40] for m in missing))
        if bad:
            detail.append("niedozwolone: " + "; ".join(b[:40] for b in bad))
        if req_any and not any_ok:
            detail.append("brak jednej z wymaganych alternatyw")
        return max(0.0, score), ("ok" if not detail else " | ".join(detail))

    return _ev


# ------------------------------------------------------------------ rejestr
_REGISTRY: list[Task] = []


def register(tasks: list[Task]) -> None:
    for task in tasks:
        if not task.level:
            task.level = compute_level(task)
        # Etykieta konkluzji zadeklarowana w treści (`Format: `Wynik: <liczba>``)
        # trafia do oceny AUTOMATYCZNIE — i do zadania, i do samego evaluatora.
        # Bez tego 26 zadań wymagało od modelu konkretnej etykiety, a ocena jej
        # nie sprawdzała: punkt brała liczba gdziekolwiek (tak wpadł fałszywy
        # pozytyw `v-top-wiek-ojciec-syn`, gdzie `syn_wiek: 12` stał obok wyniku).
        if task.answer_label is None:
            task.answer_label = label_from_prompt(task.prompt)
        params = getattr(task.evaluator, "params", None)
        if params and task.answer_label and not params.get("label"):
            params["label"] = task.answer_label
    _REGISTRY.extend(tasks)


def all_tasks() -> list[Task]:
    return list(_REGISTRY)


def get_tasks(domains: list[str] | None = None, keys: list[str] | None = None,
              categories: list[str] | None = None) -> list[Task]:
    pool = _REGISTRY
    selected = domains or categories
    if selected:
        pool = [t for t in pool if t.domain in selected]
    if keys:
        pool = [t for t in pool if t.key in keys]
    return list(pool)


def categories() -> list[str]:
    seen: list[str] = []
    for t in _REGISTRY:
        if t.domain not in seen:
            seen.append(t.domain)
    return seen


# Język PROGRAMOWANIA bierzemy z `kind` (to on decyduje o wykonaniu/testach),
# a nie z domeny — domena bywa tematyczna („dane", „debug", „algorytmy")
# i „kod w Dane" byłoby bełkotem.
_KOD_JEZYK = {
    "code": "Python", "python": "Python", "c": "C", "cpp": "C++", "java": "Java",
    "cs": "C#", "kotlin": "Kotlin", "sql": "SQL", "postgres": "SQL (PostgreSQL)",
    "ts": "TypeScript", "tf": "Terraform/HCL", "bash": "Bash",
    "powershell": "PowerShell", "javascript": "JavaScript",
}

# „po polsku", nie „po polski" — dopełniacz, nie mianownik.
_PRZYMIOT = {"pl": "polsku", "en": "angielsku"}


def language_directive(task: Task) -> str:
    """Jednozdaniowa dyrektywa językowa doklejana na POCZĄTEK promptu.

    Powód: modele (zwłaszcza chińskie) bez wyraźnej prośby mieszają języki —
    zaczynają po polsku, kończą po angielsku albo wstawiają chińskie znaki.
    Prompt po polsku sam w sobie nie jest wystarczającą instrukcją.

    Język odpowiedzi bierzemy z `lang` zadania (`pl`/`en`), a język KODU z `kind`.
    Zadania kodowe dostają jedno i drugie, bo kod ma być w języku programowania,
    a wyjaśnienie po polsku.
    """
    # WYJĄTEK: domena `instrukcje` TESTUJE posłuszeństwo poleceniom w treści.
    # Dyrektywa „[Język: odpowiedź po polsku.]" postawiona przed zdaniem
    # „Instrukcja A: odpowiedz po angielsku" zdradzałaby wynik zadania
    # `instr-priorytet` (które pyta, która instrukcja ma pierwszeństwo).
    # Te zadania same mówią, w jakim języku odpowiedzieć — nie dodajemy nic.
    if task.domain == "instrukcje":
        return ""
    kod = _KOD_JEZYK.get(task.kind)
    if kod:
        return f"[Język: kod w {kod}; komentarz i wyjaśnienie po polsku.]"
    return f"[Język: odpowiedź po {_PRZYMIOT.get(task.lang, 'polsku')}.]"


def get_task(key: str) -> Task | None:
    """Zadanie po kluczu (albo None). `quality.py` importuje tę funkcję od dawna —
    brakowało jej w module, a import był leniwy, więc błąd wychodził dopiero
    przy pierwszym użyciu."""
    for t in _REGISTRY:
        if t.key == key:
            return t
    return None


def build_user_prompt(task: Task) -> str:
    """Prompt WYSYŁANY do modelu: dyrektywa językowa + treść zadania.

    `task.prompt` zostaje nietknięty — to on jest treścią zadania i to jego
    hashuje `tasks_version`, liczy audyt promptów i pokazuje raport. Dyrektywa
    jest warstwą transportową, doklejaną dopiero przy wysyłce.
    """
    dyrektywa = language_directive(task)
    return f"{dyrektywa}\n{task.prompt}" if dyrektywa else task.prompt


def summary() -> dict[str, int]:
    counts: dict[str, int] = {}
    for t in _REGISTRY:
        counts[t.domain] = counts.get(t.domain, 0) + 1
    return counts


# ------------------------------------------------------------------ moduly
def _load() -> None:
    if _REGISTRY:
        return
    from . import (  # noqa: F401
        core, coding, data_tasks, debug_tasks, logic, lang_pl, lang_en, prog_knowledge, cs_dotnet,
        cloud_aws, typescript, formats, shells, iac_rest, riddles, engineering,
        llm_tasks, regex_tasks, shell_linux, js_tasks, msbuild_tasks, git_tasks,
        math_ext, physics_tasks, stats_prob, edge_cases, basics, crypto_tasks, logic_deduction, prob_extra, linear_alg, algorithms, structures, tools_os, logo_tasks,
        native_c_cpp, native_java, python_yaml, ms_stack, cloud_data_ml,
        dotnet_arch_bi, native_ext_tasks,
        hard_reasoning, hard_math, hard_stats, hard_top,
        adversarial,          # etap 27: pytania bez sensu / fałszywe / niemożliwe
        filozofia,            # etap 27: rozważania logiczne i matematyczne
        etap28_1,             # etap 28: uzupełnianie H/V/U, partia 1
        etap28_2,             # etap 28: partia 2 — AWS, Docker, YAML, Terraform
        etap28_3,             # etap 28: partia 3a — angielski, polski, wiedza, wektory, logo
        etap28_4,             # etap 28: partia 3b — bash, csharp, debug, instrukcje, json, llm, rest, ts, vbnet, winforms
        etap28_5,             # etap 28: partia 4 — csv, hurtownia, olap, xml
        etap28_6,             # etap 28: partia 5 — aws, docker, yaml, terraform
        etap28_7,             # etap 28: partia 6 — bash, csharp, debug, instrukcje
        etap28_8,             # etap 28: partia 7 — angielski, polski, wiedza, wektory
        etap28_9,             # etap 28: partia 8 — json, llm, logo, rest
        etap28_10,            # etap 28: partia 8b — json, llm, logo, rest (dopełnienie)
        etap28_11,            # etap 28: partia 8c — typescript, vbnet, winforms (dopełnienie)
        etap28_12,            # etap 28: partia 9a — linux, git
        etap28_13,            # etap 28: partia 9b — narzedzia, regex
        etap28_14,            # etap 28: partia 9c — dopełnienie V/U (linux, git, narzedzia, regex)
        etap28_15,            # etap 28: partia 10a — algorytmy, android, androidsdk
        etap28_16,            # etap 28: partia 10b — azure, gcp, grpc
        etap28_17,            # etap 28: partia 10c/1 — java
        etap28_18,            # etap 28: partia 10c/2 — javascript
        etap28_19,            # etap 28: partia 10c/3 — kotlin
        etap28_20,            # etap 28: partia 10d/1 — kryptografia
        etap28_21,            # etap 28: partia 10d/2 — kubernetes
        etap28_22,            # etap 28: partia 10d/3 — ml
        etap28_23,            # etap 28: partia 10e/1 — msbuild, mvvm, nhibernate
        etap28_24,            # etap 28: partia 10f — nuget, orm, powerbi
        etap28_25,            # etap 28: partia 10g — powershell, soap, sqlite
        etap28_25b,           # etap 28: partia 10g — sqlite jako wykonywalny SQL
        etap28_26,            # etap 28: partia 10h — struktury_danych
        etap28_26b,           # etap 28: partia 10h — wcf, webforms
        etap28_26c,           # etap 28: partia 10h — dopełnienie wcf, webforms
        etap28_27,            # etap 28: partia 10i — windbg, wpf
        etap28_27b,           # etap 28: partia 10i — dopełnienie windbg, wpf
        etap29_1,             # etap 29: poziom U w 9 dziedzinach, które go nie miały
        etap29_2,             # etap 29 cz. 2: domknięcie H i V (9 dziedzin)
        etap30_1,             # etap 30 cz. 1: drugie H/V/U w 7 cienkich dziedzinach
        etap30_2,             # etap 30 cz. 2: drugie H w 9 dziedzinach
        etap30_3,             # etap 30 cz. 3: drugie V w 6 dziedzinach
        etap30_4,             # etap 30 cz. 4: drugie U w 11 dziedzinach
        etap33_h,             # etap 33 cz. 1: trzecie H w 22 dziedzinach
        etap33_v,             # etap 33 cz. 2: trzecie V w 17 dziedzinach
        etap33_u,             # etap 33 cz. 3: trzecie U w 18 dziedzinach
        etap34_h,             # etap 34 cz. 1: czwarte H w 22 dziedzinach
        etap34_v,             # etap 34 cz. 2: czwarte V w 18 dziedzinach
        etap34_u,             # etap 34 cz. 3: czwarte U w 21 dziedzinach
        etap35_v,             # etap 35 cz. 2: piąte V w 33 dziedzinach
        etap35_u,             # etap 35 cz. 3: piąte U w 32 dziedzinach
        etap35_h,             # etap 35 cz. 1: piąte H w 60 dziedzinach
    )

    for module in (
        core, coding, data_tasks, debug_tasks, logic, lang_pl, lang_en, prog_knowledge, cs_dotnet,
        cloud_aws, typescript, formats, shells, iac_rest, riddles, engineering,
        llm_tasks, regex_tasks, shell_linux, js_tasks, msbuild_tasks, git_tasks,
        math_ext, physics_tasks, stats_prob, edge_cases, basics, crypto_tasks, logic_deduction, prob_extra, linear_alg, algorithms, structures, tools_os, logo_tasks,
        native_c_cpp, native_java, python_yaml, ms_stack, cloud_data_ml,
        dotnet_arch_bi, native_ext_tasks,
        hard_reasoning, hard_math, hard_stats, hard_top,
        adversarial,          # etap 27: pytania bez sensu / fałszywe / niemożliwe
        filozofia,            # etap 27: rozważania logiczne i matematyczne
        etap28_1,             # etap 28: uzupełnianie H/V/U, partia 1
        etap28_2,             # etap 28: partia 2 — AWS, Docker, YAML, Terraform
        etap28_3,             # etap 28: partia 3a — angielski, polski, wiedza, wektory, logo
        etap28_4,             # etap 28: partia 3b — bash, csharp, debug, instrukcje, json, llm, rest, ts, vbnet, winforms
        etap28_5,             # etap 28: partia 4 — csv, hurtownia, olap, xml
        etap28_6,             # etap 28: partia 5 — aws, docker, yaml, terraform
        etap28_7,             # etap 28: partia 6 — bash, csharp, debug, instrukcje
        etap28_8,             # etap 28: partia 7 — angielski, polski, wiedza, wektory
        etap28_9,             # etap 28: partia 8 — json, llm, logo, rest
        etap28_10,            # etap 28: partia 8b — json, llm, logo, rest (dopełnienie)
        etap28_11,            # etap 28: partia 8c — typescript, vbnet, winforms (dopełnienie)
        etap28_12,            # etap 28: partia 9a — linux, git
        etap28_13,            # etap 28: partia 9b — narzedzia, regex
        etap28_14,            # etap 28: partia 9c — dopełnienie V/U (linux, git, narzedzia, regex)
        etap28_15,            # etap 28: partia 10a — algorytmy, android, androidsdk
        etap28_16,            # etap 28: partia 10b — azure, gcp, grpc
        etap28_17,            # etap 28: partia 10c/1 — java
        etap28_18,            # etap 28: partia 10c/2 — javascript
        etap28_19,            # etap 28: partia 10c/3 — kotlin
        etap28_20,            # etap 28: partia 10d/1 — kryptografia
        etap28_21,            # etap 28: partia 10d/2 — kubernetes
        etap28_22,            # etap 28: partia 10d/3 — ml
        etap28_23,            # etap 28: partia 10e/1 — msbuild, mvvm, nhibernate
        etap28_24,            # etap 28: partia 10f — nuget, orm, powerbi
        etap28_25,            # etap 28: partia 10g — powershell, soap, sqlite
        etap28_25b,           # etap 28: partia 10g — sqlite jako wykonywalny SQL
        etap28_26,            # etap 28: partia 10h — struktury_danych
        etap28_26b,           # etap 28: partia 10h — wcf, webforms
        etap28_26c,           # etap 28: partia 10h — dopełnienie wcf, webforms
        etap28_27,            # etap 28: partia 10i — windbg, wpf
        etap28_27b,           # etap 28: partia 10i — dopełnienie windbg, wpf
        etap29_1,             # etap 29: poziom U w 9 dziedzinach, które go nie miały
        etap29_2,             # etap 29 cz. 2: domknięcie H i V (9 dziedzin)
        etap30_1,             # etap 30 cz. 1: drugie H/V/U w 7 cienkich dziedzinach
        etap30_2,             # etap 30 cz. 2: drugie H w 9 dziedzinach
        etap30_3,             # etap 30 cz. 3: drugie V w 6 dziedzinach
        etap30_4,             # etap 30 cz. 4: drugie U w 11 dziedzinach
        etap33_h,             # etap 33 cz. 1: trzecie H w 22 dziedzinach
        etap33_v,             # etap 33 cz. 2: trzecie V w 17 dziedzinach
        etap33_u,             # etap 33 cz. 3: trzecie U w 18 dziedzinach
        etap34_h,             # etap 34 cz. 1: czwarte H w 22 dziedzinach
        etap34_v,             # etap 34 cz. 2: czwarte V w 18 dziedzinach
        etap34_u,             # etap 34 cz. 3: czwarte U w 21 dziedzinach
        etap35_v,             # etap 35 cz. 2: piąte V w 33 dziedzinach
        etap35_u,             # etap 35 cz. 3: piąte U w 32 dziedzinach
        etap35_h,             # etap 35 cz. 1: piąte H w 60 dziedzinach
    ):
        module.fill()
        for _extra in ("fill_vb", "fill_wf"):
            if hasattr(module, _extra):
                getattr(module, _extra)()

    # Odpowiedzi referencyjne dla zadań, które miały tylko `expect` (patrz
    # `_uzupelnienia.py`). Musi być PO wszystkich `fill()` — moduły rejestrują
    # zadania leniwie, a część dopisuje `solution` we własnym `fill()`.
    from . import _uzupelnienia
    _uzupelnienia.attach(_REGISTRY)

    # Grupy oceny dla zadań, w których wymagania były dosłownie w treści pytania
    # (patrz `_grupy_ocena.py`). Nadpisuje TYLKO `evaluator` — `expect`/`solution`
    # zostają bez zmian, więc nadal istnieje jeden punkt prawdy o odpowiedzi.
    from . import _grupy_ocena
    _grupy_ocena.attach(_REGISTRY)

    # Wybrane poprawki wymagają pierwszeństwa nad późnymi grupami oceny.
    from . import _integracja_review
    _integracja_review.attach(_REGISTRY)
    from . import _shard07_completion
    _shard07_completion.attach(_REGISTRY)
    # Shard 08: celowe pierwszeństwo nad starszymi grupami i wzorcami.
    from . import _shard08_review
    _shard08_review.attach(_REGISTRY)
    # Strip ogrodzenia ``` dla evaluatorów parsujących cały tekst.
    from . import _fence_strip
    _fence_strip.attach(_REGISTRY)
    # Jawne literalne requires dla zadań liczonych przez test etap28 (ostatnie).
    from . import _literal_requires
    _literal_requires.attach(_REGISTRY)

    keys = [t.key for t in _REGISTRY]
    duplicates = {k for k in keys if keys.count(k) > 1}
    if duplicates:
        raise RuntimeError(f"zduplikowane klucze zadan: {sorted(duplicates)}")


_load()
TASKS = all_tasks()

__all__ = [
    "Task", "TASKS", "DOMAINS", "CODING_DOMAINS", "LANGUAGE_DOMAINS", "get_tasks", "categories",
    "build_user_prompt", "language_directive", "get_task", "summary", "register", "contains_all", "any_group", "forbidden",
    "number_is", "one_of", "exact", "matches", "json_equals", "choice", "word_limit_evaluator",
    "cs_static", "json",
]

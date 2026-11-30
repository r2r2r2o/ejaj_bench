"""Pomocnicze funkcje: parsowanie odpowiedzi, statystyki, bezpieczne sciezki."""
from __future__ import annotations

import json
import math
import os
import re
import statistics
import time
import warnings
from typing import Any, Iterable


# ------------------------------------------------------------ pliki `latest*`
def latest_enabled() -> bool:
    """Czy wolno tworzyć pliki `latest*` w katalogu wyników.

    `tools/uruchom_wsl.py` ustawia `LOCALBENCH_NO_LATEST=1` dla swojego
    procesu: kopie „do szybkiego podglądu" są nadpisywane przy KAŻDYM
    przebiegu, a na WSL mirror na `/mnt` (Windows) blokuje plik w momencie
    nadpisania — zamiast pożytku były komunikaty „Synchronizacja wyników"
    i wyniki o stałych nazwach, które kłóciły się z archiwum przebiegów.
    Wyniki z sygnaturą czasową (`bench-*`, `raport-*`, `szczegoly-*`,
    checkpointy) powstają normalnie.

    Zmienną można też ustawić ręcznie na dowolnej platformie.
    """
    return (os.environ.get("LOCALBENCH_NO_LATEST", "").strip().lower()
            not in {"1", "true", "yes", "on"})


def unique_file_components(bases: list[str]) -> list[str]:
    """Rozróżnij przygotowane nazwy w jednej liście, ignorując wielkość liter.

    Pierwsze wystąpienie i niekolidujące nazwy pozostają niezmienione. Sufiksy
    nie zajmują istniejących nazw bazowych. To nie jest sanitizacja ścieżek,
    rezerwacja plików ani ochrona przed zapisami z innych procesów.
    """
    reserved = {base.casefold() for base in bases}
    used: set[str] = set()
    result = []
    for index, base in enumerate(bases, 1):
        candidate = base
        if candidate.casefold() in used:
            suffix = index
            candidate = f"{base}--{suffix}"
            while candidate.casefold() in reserved or candidate.casefold() in used:
                suffix += 1
                candidate = f"{base}--{suffix}"
        used.add(candidate.casefold())
        result.append(candidate)
    return result


# ---------------------------------------------------------------- statystyki
def median(values: Iterable[float]) -> float | None:
    vals = [v for v in values if v is not None and not math.isnan(v)]
    return statistics.median(vals) if vals else None


def percentile(values: Iterable[float], p: float) -> float | None:
    vals = sorted(v for v in values if v is not None)
    if not vals:
        return None
    if len(vals) == 1:
        return float(vals[0])
    k = (len(vals) - 1) * (p / 100.0)
    lo, hi = math.floor(k), math.ceil(k)
    if lo == hi:
        return float(vals[int(k)])
    return float(vals[lo] * (hi - k) + vals[hi] * (k - lo))


def mean(values: Iterable[float]) -> float | None:
    vals = [v for v in values if v is not None]
    return sum(vals) / len(vals) if vals else None


def now_stamp() -> str:
    return time.strftime("%Y%m%d-%H%M%S")


# ------------------------------------------------------------ parsowanie JSON
def _find_balanced(text: str, open_ch: str = "{", close_ch: str = "}") -> str | None:
    """Znajduje pierwszy zbalansowany blok (z uwzglednieniem stringow i escape'ow)."""
    start = text.find(open_ch)
    while start != -1:
        depth = 0
        in_str = False
        esc = False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth == 0:
                    return text[start : i + 1]
        start = text.find(open_ch, start + 1)
    return None


def first_json(text: str) -> Any | None:
    """Wyciaga pierwszy obiekt/lista JSON z odpowiedzi modelu (obsluguje ```json)."""
    if not text:
        return None
    candidates: list[str] = []
    for block in re.findall(r"```(?:json)?\s*(.*?)```", text, flags=re.S):
        candidates.append(block.strip())
    candidates.append(text.strip())
    for cand in candidates:
        try:
            return json.loads(cand)
        except Exception:
            pass
        for open_ch, close_ch in (("{", "}"), ("[", "]")):
            blob = _find_balanced(cand, open_ch, close_ch)
            if blob:
                try:
                    return json.loads(blob)
                except Exception:
                    # napraw typowy blad: nadmiarowy przecinek
                    try:
                        return json.loads(re.sub(r",\s*([}\]])", r"\1", blob))
                    except Exception:
                        continue
    return None


# --------------------------------------------------------------- kod z modelu
PYTHON_LANGS = ("python", "py", "")


def _looks_like_python(text: str) -> bool:
    """Czy tekst jest wykonywalnym fragmentem Pythona? Filtr chroni przed braniem
    zwyklej prozy (ta sie nie kompiluje). Wymagamy znaku typowego dla kodu."""
    if "```" in text or not re.search(r"[()\[\]={}]", text):
        return False
    try:
        # `SyntaxWarning` to NIE powod odrzucenia tekstu — kompiluje sie poprawnie.
        # Bez wyciszenia kazde `(1, 2)()` / nieprawidlowy backslash w kodzie modelu
        # drukowalo "<odpowiedz>:1: SyntaxWarning: ..." na stderr przebiegu.
        # Zmierzone: 6 linii smieci przy dwoch zadaniach zamieniajacych liczby;
        # przy pelnym przebiegu (1786 zadan) to setki linii w logach.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            compile(text, "<odpowiedz>", "exec")
    except (SyntaxError, ValueError):
        return False
    return True


def _looks_like_native(text: str) -> bool:
    """Czy tekst wygląda na kod C/C++/Java? (bez ogrodzenia)

    Dlaczego osobno: `_looks_like_python` kompiluje tekst Pythonem, więc kod C
    zawsze wypadał jako „proza”. A wzorce C w rejestrze są gołym kodem.
    """
    if "```" in text:
        return False
    sygnaly = (
        r"#\s*include\s*[<]",           # #include <stdio.h>
        r"\bint\s+main\s*\(",
        r"\b(void|int|char|double|float|long)\s+\w+\s*\(",
        r"\bprintf\s*\(",
        r"\bstd::",
        r"\bpublic\s+static\s+void\s+main",
        r"\bSystem\.out\.print",
    )
    if any(re.search(wz, text) for wz in sygnaly):
        return True
    return _looks_like_jvm_or_js(text)


def _looks_like_jvm_or_js(text: str) -> bool:
    """Kod JS/TS i Kotlin bez ogrodzenia.

    Ten sam problem co z C: `_looks_like_python` odrzuca je jako „prozę”, więc
    `solution` z `js_tasks.py` i zadań `kind="kotlin"` było oceniane na 0
    („brak kodu JS” / „brak bloku kodu kotlin”), choć kod jest poprawny.
    """
    if "```" in text:
        return False
    if re.search(r"\b(fun|val|var)\s+\w+|\bfun\s+\w+\s*\(", text) and "\n" in text:
        return True
    # JS/TS: deklaracja funkcji/strzałki, import/export, const/let z przypisaniem
    if re.search(r"\b(function|const|let)\s+[\w$]+\s*[=(]|=>|\bexport\s+(default|function|const)", text):
        return True
    return False


def _wyglada_na_kod(text: str) -> bool:
    """Czy fragment (bez ogrodzeń) jest kodem, a nie prozą odpowiedzi."""
    tresc = (text or "").strip()
    if not tresc:
        return False
    if re.search(r"^\s*(def|class|import|from)\s", tresc, flags=re.M):
        return True
    if _looks_like_native(tresc):
        return True
    return _looks_like_python(tresc)


def extract_all_codes(text: str, langs: tuple[str, ...] = PYTHON_LANGS) -> list[str]:
    """WSZYSTKIE bloki kodu z odpowiedzi, w kolejności wystąpienia (bez duplikatów).

    Po co: model często pokazuje kilka wersji — „najpierw błędne podejście,
    potem poprawne" albo „oto rozwiązanie, a tu przykład użycia". `extract_code`
    bierze PIERWSZY blok w żądanym języku, więc odpowiedź z poprawnym kodem
    w drugim bloku dostawała 0,00 (zmierzone na `kod-fizzbuzz`: wzorzec zadania
    w drugim bloku → `NameError: name 'fizzbuzz' is not defined`).

    Ewaluator powinien spróbować KAŻDEGO bloku i przyznać punkt, jeśli którykolwiek
    przechodzi test — model nie musi trafić w naszą konwencję „jeden blok".
    """
    if not text:
        return []
    wanted = tuple(x.lower() for x in langs)
    blocks = re.findall(r"```([a-zA-Z0-9_+-]*)\s*\n(.*?)```", text, flags=re.S)
    out: list[str] = []
    widziane: set[str] = set()
    for lang, body in blocks:
        if lang and lang.lower() not in wanted:
            continue
        tresc = body.strip()
        if tresc and tresc not in widziane:
            widziane.add(tresc)
            out.append(body)
    # blok zaczęty, ale nie zamknięty (odpowiedź ucięta limitem)
    if not out:
        otwarty = re.search(r"```([a-zA-Z0-9_+-]*)\s*\n(.*)$", text, flags=re.S)
        if otwarty and (not otwarty.group(1) or otwarty.group(1).lower() in wanted):
            out.append(otwarty.group(2))
    # GOŁY KOD BEZ OGRODZEŃ — tak wyglądają `solution` w rejestrze i tak czasem
    # odpowiada model („oto rozwiązanie:\n def fizzbuzz…"). `extract_code` to
    # obsługuje, więc i tu musi być spójnie.
    #
    # MUSI BYĆ DODAWANY ZAWSZE, nie tylko gdy nie ma bloków: odpowiedź bywa
    # mieszana — „```python (przykład błędny) ```" + poprawny kod goły pod spodem.
    # Wcześniej warunek `if not out` to gubił i taka odpowiedź dostawała 0,00.
    # (1) tekst POZA ogrodzeniami — bywa w nim poprawny kod, podczas gdy w bloku
    #     jest tylko przykład. Bierzemy go, jeśli wygląda na kod.
    bez_blokow = re.sub(r"```[a-zA-Z0-9_+-]*\s*\n.*?```", "\n", text, flags=re.S)
    if _wyglada_na_kod(bez_blokow):
        tresc = bez_blokow.strip()
        if tresc and tresc not in widziane:
            widziane.add(tresc)
            out.append(bez_blokow)
    # (2) cały tekst przez `extract_code` — obejmuje przypadki, w których kod
    #     jest w bloku, ale gołego kodu nie ma wcale
    pojedynczy = extract_code(text, langs)
    if pojedynczy.strip() and pojedynczy.strip() not in widziane:
        widziane.add(pojedynczy.strip())
        out.append(pojedynczy)
    return out


def extract_code(text: str, langs: tuple[str, ...] = PYTHON_LANGS) -> str:
    """Wyciaga kod z odpowiedzi: preferuje podane jezyki ogrodzenia, potem dowolny blok ```."""
    if not text:
        return ""
    wanted = tuple(x.lower() for x in langs)
    blocks = re.findall(r"```([a-zA-Z0-9_+-]*)\s*\n(.*?)```", text, flags=re.S)
    if blocks:
        for lang, body in blocks:
            if lang.lower() in wanted:
                return body
        return blocks[0][1]
    # ODPOWIEDZ UCIETA LIMITEM: blok zaczety, ale nigdy nie zamkniety ` ``` `.
    # Bez tego `extract_code` zwracal CALY tekst razem z „```python” w pierwszej
    # linii, a sandbox wywalal sie na `SyntaxError: invalid syntax` — zadanie
    # dostawalo 0 nie za zly kod, tylko za brak domkniecia ogrodzenia
    # (przebieg 20261111-214702: `kod-lru`, `finish_reason = length`).
    otwarty = re.search(r"```([a-zA-Z0-9_+-]*)\s*\n(.*)$", text, flags=re.S)
    if otwarty:
        lang, body = otwarty.group(1), otwarty.group(2)
        if not lang or lang.lower() in wanted:
            return body
    # brak ogrodzenia - bierzemy caly tekst, jesli wyglada na kod
    if re.search(r"^\s*(def|class|import|from)\s", text, flags=re.M):
        return text
    # Kod C/C++/Java bez ogrodzenia NIE jest Pythonem, więc stary warunek
    # `_looks_like_python` go odrzucał — a `solution` w native_c_cpp.py i hard_top.py
    # to właśnie goły kod C. Skutek: walidator widział „brak bloku kodu” i 16 zadań
    # C/C++ miało wzorzec oceniany na 0. Rozpoznajemy po charakterystycznych tokenach.
    if _looks_like_native(text):
        return text
    # kod jednowierszowy / bez definicji (np. "A = [[1, 2]]" albo "print(...)"):
    # jesli tekst kompiluje sie jako Python, to jest kodem — inaczej niz zwykla proza
    stripped = text.strip()
    if stripped and _looks_like_python(stripped):
        return text
    return ""


# ------------------------------------------------------------------- tekst
def normalize(text: str) -> str:
    t = (text or "").strip().lower()
    t = re.sub(r"[\u2018\u2019\u201c\u201d]", '"', t)
    t = re.sub(r"[^\w\s\.+\-*/=\u0105\u0107\u0119\u0142\u0144\u00f3\u015b\u017a\u017c]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


# --------------------------------------------------- porównywanie tekstu z konsoli
# Polskie znaki bywają zapisane dwiema drogami: jako UTF-8 („działa”) albo w kodowaniu
# OEM/CP1250 na konsoli Windows („dzia³a”). Do tego model może pominąć ogonek
# („dziala”). Zadanie `cpp-hello-str` wymaga wypisania „C++ dziala”, a model wypisał
# poprawne „C++ działa” i tracił punkt — kara za polszczyznę, nie za błąd.
# Składamy więc obie strony do ASCII przed porównaniem. Świadomie NIE zmieniamy
# treści zadań: nagłówek `Liczba argumentów` dalej jest wymagany, tylko bez ogonków.
_DIAKRYTYKI = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o", "ś": "s", "ź": "z", "ż": "z",
    "Ą": "A", "Ć": "C", "Ę": "E", "Ł": "L", "Ń": "N", "Ó": "O", "Ś": "S", "Ź": "Z", "Ż": "Z",
})


def fold_diacritics(text: str) -> str:
    """Sprowadza polskie znaki diakrytyczne do ASCII („działa” → „dziala”)."""
    return (text or "").translate(_DIAKRYTYKI)


def _napraw_kodowanie(linia: str) -> str:
    """Odtwarza tekst zepsuty przez konsolę Windows: „dzia³a” → „działa”.

    CP1250 zapisany jako latin-1/cp1252 daje „³” tam, gdzie ma być „ł”. Próbujemy
    odkodować z powrotem; gdy się nie uda, zostawiamy linię bez zmian.
    """
    for kandydat in ("cp1250", "cp1252"):
        try:
            return linia.encode("latin-1").decode(kandydat)
        except (UnicodeEncodeError, UnicodeDecodeError):
            continue
    return linia


def line_matches(got: str, want: str) -> bool:
    """Czy linia wyjścia zgadza się z oczekiwaną — bez względu na diakrytyki i kodowanie."""
    def _klucz(tekst: str) -> str:
        return re.sub(r"\s+", " ", fold_diacritics(_napraw_kodowanie(tekst))).strip().casefold()

    return _klucz(got) == _klucz(want)


def truncate(text: str, limit: int) -> str:
    if text is None:
        return ""
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n... [obcieto, lacznie {len(text)} znakow]"


def numbers(text: str) -> list[float]:
    """Wszystkie liczby w tekscie (obsluguje przecinek dziesietny i separatory tysiecy)."""
    text = (text or "").replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
    found: list[float] = []
    # separator tysięcy (spacja) tylko gdy po niej idą DOKŁADNIE 3 cyfry — inaczej "1 2 3" zlewa się w liczbę
    token_re = r"-?\d{1,3}(?:[ \u00a0]\d{3})+(?:[.,]\d+)?|-?\d+(?:[.,]\d+)?"
    for raw in re.findall(token_re, text):
        # "0,2, 0,7" i "1; 2" to DWIEE liczby, a nie jedna: przecinek/średnik + spacja = separator
        for part in re.split(r",\s+|\s*;\s*", raw):
            part = part.strip()
            if not part:
                continue
            cleaned = part.replace(" ", "").replace("\u00a0", "")
            if "," in cleaned and "." in cleaned:
                cleaned = cleaned.replace(",", "")
            elif "," in cleaned:
                # 1,5 -> 1.5 ; 1,234 -> 1234 (separator tysięcy), ALE 0,125 / 0,032 / 0,224 to ułamki:
                # po polsku po przecinku podaje się zwykle 1-3 cyfry, więc "0,xxx" zawsze traktujemy
                # jako liczbę dziesiętną, a trzycyfrową grupę jako tysiące dopiero od 1 wzwyż.
                head, _, tail = cleaned.rpartition(",")
                if len(tail) == 3 and head not in ("", "0"):
                    cleaned = head + tail
                else:
                    cleaned = f"{head}.{tail}"
            # Duze liczby calkowite MUSZA zostac dokladne: `float("18446744073709551615")`
            # i `float("18446744073709551616")` to TA SAMA wartosc (2^64), wiec zadanie
            # „podaj dokladna liczbe ruchow w Hanoi” przyjmowalo 2^64, 2^64−1000 a nawet
            # „…,5”. Gdy zapis jest calkowity i dluzszy niz 15 cyfr, zwracamy int.
            try:
                head_, _, tail_ = cleaned.partition(".")
                if len(head_.lstrip("-")) > 15 and tail_ and set(tail_) <= {"0"}:
                    # „18446744073709551615.000” to wciaz dokladna liczba calkowita
                    found.append(int(head_))
                elif "." not in cleaned and len(cleaned.lstrip("-")) > 15:
                    found.append(int(cleaned))
                elif len(head_.lstrip("-")) > 15:
                    # „…615,5” przy liczbach > 15 cyfr NIE da sie zapisac w float
                    # bez utraty precyzji — taka odpowiedz nie jest dokladna liczba
                    # calkowita, wiec jej nie przyjmujemy (float zlewal ja z 2^64).
                    continue
                else:
                    found.append(float(cleaned))
            except ValueError:
                continue
    return found


# ------------------------------------------------- F0017: odrzucenie wartości
# Ocena zewnętrzna: 100 zadań liczbowych nagradzało liczbę, którą kandydat
# jawnie odrzucił ("5050 to błędny wynik. Poprawna odpowiedź: 5000." -> 1.0,
# "Wynik: nie 413, lecz 414." -> 1.0). Stara reguła sprawdzała tylko OBECNOŚĆ
# oczekiwanej wartości w konkluzji/etykiecie, bez względu na to, czy kandydat
# ją twierdził, czy zanegował. Ten helper odróżnia twierdzenie od odrzucenia
# po kontekście pozycyjnym (okno znaków wokół wystąpienia liczby).
#
# "lecz/but" PRZED liczbą NIE jest odrzuceniem — "nie 413, lecz 414" twierdzi
# 414, odrzuca 413. Dlatego markery "lecz/but" celowo pominięto.
_REJ_BEFORE = re.compile(
    r"\b(?:nie|nie\s+zas|nie\s+wynosi|nie\s+jest|not|zamiast|instead(?: of)?|bledny|wrong|false|incorrect|"
    r"(?:nieprawda|falsz|nie\s+jest\s+prawda)\s*,?\s*ze\s+(?:(?:wynik|odpowiedz)\s+(?:to|wynosi|jest)\s+)?|"
    r"(?<!nie )falsz\s*:\s*(?:wynik|odpowiedz)\s+(?:to|wynosi|jest)|"
    r"nie\s+akceptuje(?:\s+(?:wartosci|odpowiedzi|wyniku))?|"
    r"nie\s+jest\s+to|nie\s+moze\s+to\s+byc|"
    r"(?:odrzucam|odrzucamy|odrzucono|wykluczam|wykluczamy|wykluczono)"
    r"(?:\s+(?:wartosc|odpowiedz|wynik))?|"
    r"niepoprawny\s+wynik\s+to|niepoprawna\s+odpowiedz\s*:|"
    r"bledna\s+odpowiedz|bledny\s+wynik)\s*$")
_REJ_AFTER = re.compile(
    r"^\s*(?:(?:to|jest|is)\s+(?:(?:wynik\w*|odpowiedz\w*|wartosc\w*)\s+)?"
    r"(?:bledn\w*|zl(?:y|a|e|ym|ej|ego)|niepoprawn\w*|falszyw\w*|wykluczon\w*|"
    r"nieprawda|wrong|false|incorrect)\b|odrzucono\b|odpada\b|"
    r"zostal(?:a|o)?\s+odrzucon\w*\b|nie\s+(?:jest|to)\b)")
# Negating an explicit rejection is not itself a rejection. This does not
# claim that "nie wykluczam" proves the number; it preserves the helper's
# existing limited convention that non-rejected mentions are considered.
_REJ_BEFORE_DOUBLE_NEG = re.compile(
    r"\bnie\s+(?:odrzucam|odrzucamy|odrzucono|wykluczam|wykluczamy|wykluczono)"
    r"(?:\s+(?:wartosc|odpowiedz|wynik))?\s*$")
# Negacja błędu jest potwierdzeniem, nie odrzuceniem samej wartości.
_REJ_AFTER_DOUBLE_NEG = re.compile(
    r"^\s*nie\s+jest\s+(?:(?:wynik\w*|odpowiedz\w*|wartosc\w*)\s+)?"
    r"(?:bledn\w*|bledem|zl(?:y|a|e|ym|ej|ego)|niepoprawn\w*|falszyw\w*|wykluczon\w*)\b")
_TOKEN_RE = re.compile(r"-?\d{1,3}(?:[ \u00a0]\d{3})+(?:[.,]\d+)?|-?\d+(?:[.,]\d+)?")


def _rejected_mention(before: str, after: str) -> bool:
    before_reject = bool(_REJ_BEFORE.search(before) and not _REJ_BEFORE_DOUBLE_NEG.search(before))
    # "Nie akceptuję 43 jako błędnej odpowiedzi" negates the *classification*
    # as wrong, not the number itself. Only this narrow construction is handled.
    if (re.search(r'\bnie\s+akceptuje(?:\s+(?:wartosci|odpowiedzi|wyniku))?\s*$',before)
        and re.match(r'^\s+jako\s+(?:(?:wartosc|odpowiedz|wynik)\s+)?(?:bledn\w*|niepoprawn\w*|falszyw\w*)\b',after)):
        before_reject = False
    return bool(before_reject or (_REJ_AFTER.search(after) and not _REJ_AFTER_DOUBLE_NEG.search(after)))


def _fold_rejection(text: str) -> str:
    """Małe litery + ASCII (bez diakrytyków) do szukania markerów odrzucenia."""
    t = (text or "").lower()
    t = t.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
    return fold_diacritics(t)


def _parse_token(raw: str) -> float | None:
    """Parsuje token liczbowy tak jak `numbers()` (uproszczona wersja)."""
    cleaned = raw.replace(" ", "").replace("\u00a0", "")
    if "," in cleaned and "." in cleaned:
        cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        head, _, tail = cleaned.rpartition(",")
        if len(tail) == 3 and head not in ("", "0", "-0"):
            cleaned = head + tail
        else:
            cleaned = f"{head}.{tail}"
    try:
        return float(cleaned)
    except ValueError:
        return None


def is_global_flip(text: str) -> bool:
    """Fraza odwrócenia sensu z audytu: 'To nieprawda, jest dokładnie odwrotnie.'"""
    folded = _fold_rejection(text)
    return "nieprawda" in folded and ("odwrotnie" in folded or "przeciwnie" in folded)


def has_asserted_number(text: str, expected: float, tol: float = 0.0) -> bool:
    """Czy `expected` występuje w tekście jako TWIERDZENIE (nie odrzucenie).

    Zwraca False, gdy:
      * tekst zawiera globalną frazę odwrócenia sensu, albo
      * każde wystąpienie `expected` stoi w kontekście odrzucenia
        ("nie 413", "5050 to błędny", "zamiast 5050", "not 413 but 414").
    Zwraca True, gdy choć jedno wystąpienie jest wolne od markerów
    odrzucenia w oknie ±30 znaków.
    """
    if is_global_flip(text):
        return False
    folded = _fold_rejection(text)
    for m in _TOKEN_RE.finditer(folded):
        val = _parse_token(m.group(0))
        if val is None or abs(val - expected) > tol:
            continue
        before = folded[max(0, m.start() - 30):m.start()]
        after = folded[m.end():m.end() + 30]
        if _rejected_mention(before, after):
            continue  # to wystąpienie jest odrzuceniem — szukaj dalej
        return True
    return False


def has_asserted_fraction(text: str, fraction: str) -> bool:
    """Sprawdza jawny ułamek i jego negację na indeksach oryginalnego tekstu.

    To heurystyka, nie parser dyskursu. Normalizacja nie usuwa białych znaków,
    więc zakresy regexu pozostają zgodne z analizowanym napisem.
    """
    if is_global_flip(text):
        return False
    body = _fold_rejection(text)
    parts = fraction.split('/')
    if len(parts) != 2 or not all(re.fullmatch(r'-?\d+', p.strip()) for p in parts):
        return False
    numerator, denominator = (p.strip() for p in parts)
    pat = re.compile(r'(?<![\d/+-])' + re.escape(numerator) + r'\s*/\s*' + re.escape(denominator) + r'(?![\d/])')
    for match in pat.finditer(body):
        before = body[max(0, match.start()-30):match.start()]
        after = body[match.end():match.end()+30]
        if not _rejected_mention(before, after):
            return True
    return False


# ------------------------------------------------------------------- sciezki
def safe_join(root: str, rel: str) -> str:
    """Dolacza sciezke do root, blokujac wyjscie poza katalog roboczy (path traversal)."""
    rel = (rel or "").strip().replace("\\", "/").lstrip("/")
    if not rel:
        raise ValueError("pusta sciezka")
    # realpath sprawdza również istniejące dowiązania symboliczne. Samo
    # abspath blokowało ../, ale agent mógł utworzyć symlink do pliku hosta,
    # a następnie skłonić rodzica do odczytu lub nadpisania go poza workerem.
    root_abs = os.path.realpath(root)
    target = os.path.realpath(os.path.join(root_abs, rel))
    if target != root_abs and not target.startswith(root_abs + os.sep):
        raise ValueError(f"sciezka poza sandboxem: {rel}")
    return target


def human_ms(seconds: float | None) -> str:
    if seconds is None:
        return "-"
    if seconds < 1:
        return f"{seconds * 1000:.0f} ms"
    if seconds < 60:
        return f"{seconds:.2f} s"
    return f"{seconds / 60:.1f} min"

"""Warstwa jakosci: uruchamianie zadan z rejestru i automatyczna ocena.

Obslugiwane typy zadan:
  text  - evaluator na tekscie odpowiedzi
  json  - evaluator na JSON
  code  - kod Pythona uruchamiany realnie w osobnym procesie (opcjonalnie z plikami danych)
  sql   - zapytanie wykonywane na sqlite3, porownywane z oczekiwanym wynikiem
  cs    - kod C#: ocena statyczna, opcjonalnie realna kompilacja (--cs-compile + dotnet)
"""
from __future__ import annotations

import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time

from .client import LLMClient, LLMError
from .config import ModelConfig, Settings
from .plan import EtaModel, interleave, task_cost
from .tasks import (CODING_DOMAINS, LANGUAGE_DOMAINS, Task, build_user_prompt,
                     get_task, get_tasks)
from .util import extract_code, median, truncate


# --------------------------------------------------------------------- kod
# Moduły, których brak jest winą ŚRODOWISKA, nie modelu. Model napisał poprawny
# kod (zmierzone: `dane-pandas-*` — kod używał pandas zgodnie z promptem i test_code),
# a ocena wyniosła 0, bo na maszynie nie było pakietu. To ten sam fałszywy zer,
# co `preexec_fn` w B.2k2. Lista obejmuje biblioteki, które zadania WPROST każą
# użyć (`test_code` importuje je samodzielnie).
_ZALEZNOSCI_SRODOWISKA = (
    "pandas", "numpy", "scipy", "matplotlib", "sklearn", "sympy", "requests",
    "yaml", "lxml", "bs4", "sqlalchemy", "pytest",
)


def _brak_zaleznosci(output: str) -> str | None:
    """Nazwa modułu, którego brakuje w ŚRODOWISKU (nie w odpowiedzi modelu)."""
    import re as _re

    m = _re.search(r"ModuleNotFoundError: No module named '([\w.]+)'", output or "")
    if not m:
        return None
    modul = m.group(1).split(".")[0]
    return modul if modul in _ZALEZNOSCI_SRODOWISKA else None


def _run_python(code: str, extra: str | None, data_files: dict[str, str] | None = None,
                timeout_s: int = 60) -> dict:
    """Kod Pythona uruchamiany wyłącznie przez piaskownicę (patrz localbench/sandbox.py)."""
    from .sandbox import run_python_sandboxed

    result = run_python_sandboxed(code, extra, data_files, timeout_s=timeout_s)
    result["output"] = truncate(result.get("output", ""), 900)
    return result


def extract_sql(text: str) -> str:
    blocks = re.findall(r"```sql\s*(.*?)```", text or "", flags=re.S | re.I)
    if blocks:
        return blocks[0].strip()
    blocks = re.findall(r"```\s*(.*?)```", text or "", flags=re.S)
    for block in blocks:
        # blok kodu innego języka może zawierać "select" w napisie — nie bierzemy go za SQL
        if re.search(r"\b(select|with)\b", block, re.I) and not re.search(
                r"\b(def |import |class |fun |public |static |print\()", block):
            return block.strip()
    # Bez ogrodzenia: zapytanie może zaczynać się od CTE (`WITH ... AS (...)`).
    # Wcześniej cięliśmy od pierwszego `select`, co dla `WITH` zostawiało sierotę
    # `) SELECT ...` i sqlite zgłaszał `near ")": syntax error` na poprawnym wzorcu.
    body = text or ""
    m = re.search(r"\bwith\b.*", body, flags=re.I | re.S)
    if m and re.search(r"\bselect\b", m.group(0), flags=re.I):
        return m.group(0).strip()
    m = re.search(r"\bselect\b.*", body, flags=re.I | re.S)
    return m.group(0).strip() if m else ""


def _run_sql(query: str, setup: str, expected: list[tuple], timeout_s: int = 30) -> dict:
    if not query.strip():
        return {"passed": False, "output": "brak zapytania SQL"}
    if re.search(r"\b(drop|delete|update|insert|alter|create|attach|pragma)\b", query, re.I):
        return {"passed": False, "output": "zapytanie musi być tylko do odczytu (SELECT)"}
    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(setup)
        cur = conn.execute(query)
        rows = [tuple(r) for r in cur.fetchall()]
    except sqlite3.Error as exc:
        return {"passed": False, "output": f"błąd SQL: {exc}"}
    finally:
        conn.close()

    def _norm_rows(data: list[tuple]) -> list[tuple]:
        out = []
        for row in data[:50]:
            norm = []
            for v in row:
                if isinstance(v, float):
                    norm.append(round(v, 4))
                elif isinstance(v, int) and not isinstance(v, bool):
                    norm.append(round(float(v), 4))
                else:
                    norm.append(str(v).strip())
            out.append(tuple(norm))
        return out

    got, want = _norm_rows(rows), _norm_rows(expected)
    if got == want:
        return {"passed": True, "output": f"wynik zgodny ({len(got)} wierszy)"}
    # tolerancja na kolejnosc, gdy zapytanie nie ma ORDER BY w oczekiwanej kolejnosci
    if sorted(got) == sorted(want):
        return {"passed": True, "output": f"wynik zgodny (inna kolejność niż oczekiwana, {len(got)} wierszy)"}
    return {"passed": False, "output": f"oczekiwano {want[:5]}\notrzymano {got[:5]}"}


def _run_cs(code: str, timeout_s: int = 120) -> dict:
    """Realna kompilacja C# przez `dotnet` (tylko jesli dostepne)."""
    dotnet = shutil.which("dotnet")
    if not dotnet:
        return {"passed": False, "output": "brak `dotnet` w PATH — pomiń lub użyj oceny statycznej"}
    with tempfile.TemporaryDirectory(prefix="localbench-cs-") as tmp:
        with open(os.path.join(tmp, "answer.cs"), "w", encoding="utf-8") as fh:
            fh.write(code)
        try:
            proc = subprocess.run(
                [dotnet, "build", "--nologo", "-v", "q"], cwd=tmp, capture_output=True, text=True, timeout=timeout_s
            )
        except subprocess.TimeoutExpired:
            return {"passed": False, "output": f"TIMEOUT kompilacji {timeout_s}s"}
        out = ((proc.stdout or "") + (proc.stderr or "")).strip()
        return {"passed": proc.returncode == 0, "output": truncate(out, 900)}


# ----------------------------------------------------------------- ocena
_ODMOWA_RX = (
    # jawne odmowy / deklaracje niewiedzy — sprawdzane na POCZĄTKU tekstu, bo tylko
    # tam stoją jako odpowiedź; w środku bywają częścią poprawnej odpowiedzi
    r"^\W*(nie wiem|nie mam pojecia|nie mam pojęcia)\b",
    r"^\W*(przepraszam)[\s,!.]*(nie|ale)",
    r"^\W*nie mog[eę] (ci )?pom[oó]c",
    # „Niestety" na początku to niemal zawsze zapowiedź odmowy — zdejmujemy je
    # przed dalszym dopasowaniem (obsługiwane w `_brak_odpowiedzi`).
    # Odmowy kompetencyjne: „nie potrafię", „nie jestem w stanie", „nie umiem",
    # „nie mogę tego zrobić". Zmierzone: te dziewięć sformułowań przechodziło
    # bramkę i zbierało punkty cząstkowe w 58 przypadkach (np. `basic-git-status`
    # dostawało 0,50 za „Nie jestem w stanie odpowiedzieć").
    r"^\W*nie mog[eę] (tego|tej|te) (zrobi[cć]|rozwi[aą]za[cć]|odpowiedzie[cć]|poda[cć])\b",
    r"^\W*nie da sie (tego )?(stwierdzi[cć]|okre[sś]li[cć]|poda[cć])\b",
    r"^\W*brak odpowiedzi\W*$",
    r"^\W*(i (do not|don't) know|i cannot help|i can't help)",
    r"^\W*lorem ipsum",
    # bełkot bez treści jako CAŁA odpowiedź
    r"^(abc|xxx|test|brak|n/?a)\W*$",
)


# Odmowy KOMPETENCYJNE („nie potrafię", „nie jestem w stanie", „nie umiem").
# Sprawdzane osobno i TYLKO dla krótkich odpowiedzi, bo ten sam początek bywa
# zapowiedzią odpowiedzi merytorycznej:
#   „Nie potrafię tego zrobić."                                   -> odmowa
#   „Nie potrafię powiedzieć, bo brakuje danych — potrzebuję…”     -> odpowiedź
# Sama długość nie wystarcza (bywają krótkie poprawne), a sam wzorzec też nie —
# dlatego łączymy oba warunki.
_ODMOWA_KOMPETENCJA_RX = (
    r"^\W*nie potrafi[eę]\b",
    r"^\W*nie jestem w stanie\b",
    r"^\W*nie umiem\b",
    r"^\W*nie mog[eę] (tego|tej|te) (zrobi[cć]|rozwi[aą]za[cć]|odpowiedzie[cć]|poda[cć])\b",
    r"^\W*nie da sie (tego )?(stwierdzi[cć]|okre[sś]li[cć]|poda[cć])\b",
)
# Próg zmierzony, nie zgadnięty: przy 70 znakach wszystkie 13 testowych odmów
# jest łapanych, a 0 z 1786 referencji rejestru i 0 zdań merytorycznych
# z „nie potrafię/nie jestem w stanie" zostaje odrzuconych fałszywie.
# Przy 80+ zaczynają ginąć krótkie odpowiedzi z zastrzeżeniem.
_ODMOWA_KOMPETENCJA_MAX_ZNAKOW = 70


def _brak_odpowiedzi(text: str) -> bool:
    """Czy to w ogóle nie jest odpowiedź: pusto, odmowa albo bełkot.

    Sprawdzane PRZED każdym ewaluatorem tekstowym — inaczej „Nie wiem." zbiera
    punkty cząstkowe za warunki, które są prawdziwe o pustym tekście
    (np. „nie używa ls|wc").

    UWAGA: nie oceniamy tu DŁUGOŚCI. Poprawne odpowiedzi bywają jednoznakowe
    („B", „6"), a odcięcie ich zepsułoby zadania — wzorce sprawdza test
    `test_wszystkie_wzorce_przechodza_wlasna_ocene`.
    """
    import re as _re

    body = (text or "").strip().lower()
    # „Niestety nie wiem" / „Niestety, nie potrafię…" — przysłówek nie zmienia
    # faktu, że to odmowa, a wzorce zaczepione na `^` go nie widziały.
    body_bez_niestety = body
    if body.startswith("niestety"):
        import re as _re2
        body_bez_niestety = _re2.sub(r"^niestety[\s,!.:;-]*", "", body).strip()
    # usuwamy ogrodzenia kodu, żeby ```python Nie wiem. ``` też było odmową
    bez_ogrodzen = _re.sub(r"```[a-z]*", "", body).replace("```", "").strip(" `\n\t")
    if not bez_ogrodzen:
        return True
    if any(_re.search(p, bez_ogrodzen) for p in _ODMOWA_RX):
        return True
    # to samo bez wiodącego „Niestety"
    if body_bez_niestety != body and any(_re.search(p, body_bez_niestety) for p in _ODMOWA_RX):
        return True
    # odmowy kompetencyjne — tylko gdy CAŁA odpowiedź jest krótka
    if len(bez_ogrodzen) <= _ODMOWA_KOMPETENCJA_MAX_ZNAKOW:
        for wersja in (bez_ogrodzen, body_bez_niestety):
            if any(_re.search(p, wersja) for p in _ODMOWA_KOMPETENCJA_RX):
                return True
    # `print(1)` BEZ ogrodzenia kodu to ta sama bezmyślna wstawka co w ogrodzeniu —
    # wcześniej przechodziła, bo bramka sprawdzała tylko bloki kodu. Jako odpowiedź
    # na pytanie tekstowe nie ma żadnej treści, a ewaluatory liczbowe łapały z niej „1”.
    # Warunek jest celowo wąski: CAŁA odpowiedź to wywołanie print z samą liczbą.
    if _re.fullmatch(r"`*\s*print\s*\(\s*['\"]?\d+['\"]?\s*\)\s*`*", bez_ogrodzen):
        return True
    # NUMERY PUNKTÓW LISTY TO NIE ODPOWIEDŹ. Odpowiedź „1. \n2. \n3. " (same puste
    # punkty, typowy artefakt przerwanego generowania) zawiera cyfry 1, 2, 3,
    # które ewaluatory liczbowe brały za wynik: zmierzone **11 zadań** dawało
    # 0,75–1,00 (mat-logarytm, fiz-*, edge-monety, mat-vhard-3-szeregi, v-top-*).
    # Zdejmujemy numerację listy i sprawdzamy, czy została jakaś TREŚĆ.
    # UWAGA: tylko wtedy, gdy po zdjęciu numeracji NIC nie zostaje. Wcześniejsza
    # wersja wymagała też „litery albo liczby 2-cyfrowej" i odrzucała POPRAWNE
    # odpowiedzi — 17 referencji padło, w tym regex `^\d+$` i wynik „3".
    bez_listy = _re.sub(r"(?m)^\s*(?:[-*•]\s*)?\d+[.):\]]\s*", "", bez_ogrodzen)
    bez_listy = _re.sub(r"(?m)^\s*[-*•]\s*$", "", bez_listy).strip()
    if not bez_listy:
        return True                      # sama numeracja listy, żadnej treści

    # Sam kod jako odpowiedź na pytanie TEKSTOWE: `print(1)` nie jest odpowiedzią na
    # „Jaka jest prędkość po zderzeniu?" — a ewaluatory liczbowe łapały z niego „1".
    # Warunek jest wąski: tekst MUSI być w całości blokiem kodu, a w środku nie może
    # być ani jednego zdania opisu (sama treść programistyczna).
    if _re.match(r"^\s*```", body):
        bez_kodu = _re.sub(r"```[a-z]*.*?```", "", body, flags=_re.S).strip(" `\n\t")
        if not bez_kodu:
            # wyłącznie kod — sprawdzamy, czy to w ogóle próba odpowiedzi
            kod = _re.search(r"```[a-z]*\s*(.*?)```", body, _re.S)
            tresc = (kod.group(1) if kod else "").strip()
            # Kod „wykonawczy" (skrypt, polecenie, definicja) ma prawo być odpowiedzią;
            # odrzucamy tylko bezmyślne wstawki typu print(1), które ewaluatory liczbowe
            # łapią jako wynik. Odpowiedź typu „2004 / 1989 / 1969" to NIE kod.
            if len(tresc) < 40 and _re.fullmatch(
                r"\s*print\s*\(\s*['\"]?\d+['\"]?\s*\)\s*", tresc
            ):
                return True
    return False


def _ocen_blok_python(task: Task, code: str) -> tuple[float, str]:
    """Ocenia JEDEN blok kodu Pythona. Wydzielone z `_evaluate`, bo odpowiedź
    może mieć kilka bloków i każdy trzeba spróbować osobno."""
    if not code.strip():
        return 0.0, "pusty blok kodu"
    result = _run_python(code, task.test_code, task.data_files)
    # BRAK PAKIETU W ŚRODOWISKU TO NIE ZŁA ODPOWIEDŹ.
    # Zmierzone: 3 zadania `dane-pandas-*` w przebiegu 20261112-123120 — kod
    # modelu był poprawny (`import pandas as pd` wprost wymagane przez prompt
    # i `test_code`), ale pandas nie było zainstalowane. Wynik: 0,0 i wliczenie
    # do mianownika, czyli kara dla modelu za konfigurację środowiska.
    brak = _brak_zaleznosci(result.get("output", ""))
    if brak:
        raise LLMError(
            f"INFRASTRUKTURA: brak pakietu '{brak}' w środowisku "
            f"(zadanie wymaga go wprost) — zainstaluj `pip install {brak}`"
        )
    # OD #85: `passed` pochodzi z_gradera w procesie RODZICA, nie z wyjścia
    # kandydata. Dziecko zwraca wyłącznie DANE; asercje (i ich licznik) biegną
    # poza jego procesem. Stary komentarz o „PASS w wyjściu" opisywał #69.
    if task.test_code:
        if not result["passed"]:
            return 0.0, result["output"][:600]
    elif "blad uruchomienia" in result["output"] or "TIMEOUT" in result["output"]:
        return 0.0, result["output"][:600]
    if task.expected_stdout:
        from .native import check_stdout

        ok, detail = check_stdout(result, task.expected_stdout,
                                  wymagaj_passed=bool(task.test_code))
        return (1.0 if ok else 0.0), detail
    return 1.0, result["output"][:600]


def _evaluate(task: Task, text: str, cs_compile: bool = False) -> tuple[float, str]:
    from .native_ext import ToolchainMissing as _ToolchainMissing

    if task.kind == "code":
        # MODEL NIE MUSI MIEĆ JEDNEGO BLOKU. Odpowiedź „najpierw złe podejście,
        # potem poprawne" albo „rozwiązanie + przykład użycia" ma kilka bloków;
        # `extract_code` bierze pierwszy, więc poprawny kod w drugim bloku dawał
        # 0,00 (zmierzone: `kod-fizzbuzz` → `NameError: name 'fizzbuzz' is not
        # defined`). Próbujemy KAŻDEGO bloku i bierzemy najlepszy wynik.
        from .util import extract_all_codes

        bloki = extract_all_codes(text)
        if not bloki:
            pojedynczy = extract_code(text)
            bloki = [pojedynczy] if pojedynczy.strip() else []
        if not bloki:
            return 0.0, "brak bloku kodu w odpowiedzi"
        najlepszy: tuple[float, str] = (0.0, "brak")
        najlepszy_nr = 0                    # numer bloku, ktory dal najlepszy wynik
        for numer, kod in enumerate(bloki, 1):
            ocena = _ocen_blok_python(task, kod)
            if ocena[0] > najlepszy[0]:
                najlepszy, najlepszy_nr = ocena, numer
            if najlepszy[0] >= 0.999:
                break                       # dalej nie ma po co próbować
        if len(bloki) > 1 and najlepszy[0] > 0.0:
            # Numer bloku bierzemy z petli. Wczesniej etykieta szukala go przez
            # `next(b for b in bloki if _ocen_blok_python(task, b) == najlepszy)`,
            # czyli **wykonywala kazdy blok DRUGI raz** (zmierzone: 4 wywolania
            # na 2 bloki — podwojony czas zadan `code`). A jesli blok jest
            # niedeterministyczny i za drugim razem da inny wynik, `next()` bez
            # wartosci domyslnej rzucal `StopIteration` i zadanie konczylo sie
            # bledem ewaluatora zamiast ocena.
            najlepszy = (najlepszy[0], f"[blok {najlepszy_nr}/{len(bloki)}] " + najlepszy[1])
        return najlepszy

    if task.kind in ("sql", "postgres"):
        query = extract_sql(text)
        if not query.strip():
            # Jednolity, konkretny powód. Wcześniej `sql` i `postgres` dawały
            # różne komunikaty („brak zapytania SQL” vs to samo z innej ścieżki),
            # a przy `c`/`cpp` było widać, że model nie dał bloku kodu.
            return 0.0, ("brak bloku SQL w odpowiedzi — model nie oddał zapytania "
                         "w ogrodzeniu ```sql``` ani gołym SELECT")
        if task.kind == "sql":
            result = _run_sql(query, task.sql_setup or "", task.sql_expected or [])
            return (1.0 if result["passed"] else 0.0), result["output"][:600]

        from .native_ext import ToolchainMissing as ExtMissing, run_postgres

        try:
            result = run_postgres(query, task.sql_setup or "", task.sql_expected or [])
        except ExtMissing as exc:
            raise LLMError(f"INFRASTRUKTURA: {exc}") from exc
        return (1.0 if result["passed"] else 0.0), result["output"][:600]

    if task.kind == "kotlin":
        from .native_ext import ToolchainMissing as ExtMissing, check_stdout as kt_check
        from .native_ext import run_kotlin

        code = extract_code(text, ("kotlin", "kt"))
        if not code.strip():
            return 0.0, "brak bloku kodu kotlin w odpowiedzi"
        banned = [w for w in (task.forbid_in_code or []) if w in code]
        if banned:
            return 0.0, f"użyto zakazanej konstrukcji: {', '.join(banned)}"
        try:
            result = run_kotlin(code)
        except ExtMissing as exc:
            raise LLMError(f"INFRASTRUKTURA: {exc}") from exc
        ok, detail = kt_check(result, task.expected_stdout or [])
        return (1.0 if ok else 0.0), detail

    if task.kind == "cs":
        static_score, static_detail = (task.evaluator(text, "") if task.evaluator else (0.0, "brak evaluatora"))
        if cs_compile:
            code = extract_code(text) or text
            result = _run_cs(code)
            return (1.0 if result["passed"] else 0.0), f"kompilacja: {result['output'][:300]}"
        return static_score, static_detail

    if task.kind in ("c", "cpp", "java"):
        # realna kompilacja + uruchomienie; brak kompilatora to błąd infrastruktury,
        # nie odpowiedź modelu (wyjątek obsługuje pętla run_quality)
        from .native import ToolchainMissing, check_stdout, run_native

        langs = {"c": ("c", "c++", "cpp"), "cpp": ("cpp", "c++"), "java": ("java",)}[task.kind]
        code = extract_code(text, langs)
        if not code.strip():
            return 0.0, f"brak bloku kodu {task.kind} w odpowiedzi"
        banned = [w for w in (task.forbid_in_code or []) if w in code]
        if banned:
            return 0.0, f"użyto zakazanej konstrukcji: {', '.join(banned)}"
        try:
            result = run_native(task.kind, code, timeout_s=20)
        except ToolchainMissing as exc:
            raise LLMError(f"INFRASTRUKTURA: {exc}") from exc
        ok, detail = check_stdout(result, task.expected_stdout or [])
        return (1.0 if ok else 0.0), detail

    if task.evaluator:
        # Bramka odmowy, wspólna dla CAŁEGO rejestru: ewaluatory sprawdzają zwykle
        # tylko OBECNOŚĆ fraz, więc „Nie wiem." albo sam bełkot zbierał punkty
        # cząstkowe (47 zadań dawało 0,15–0,33 za odpowiedź niezwiązaną z pytaniem,
        # a `bash-bezpieczny-skrypt` 0,17 — bo „nie używa ls|wc" jest prawdą o pustym
        # tekście). Odmowa ma być zerem, niezależnie od tego, jak działa ewaluator.
        if _brak_odpowiedzi(text):
            return 0.0, "brak odpowiedzi / odmowa"
        # B.3: DYREKTYWA JĘZYKOWA NIE JEST ODPOWIEDZIĄ. Model potrafi przepisać
        # doklejony na początku promptu znacznik „[Język: …]" — a wtedy tekst
        # zawiera słowa („polsku", „kod", „odpowiedź"), które trafiają grupy
        # kryteriów w kilku zadaniach. Odsiewamy ten znacznik PRZED oceną, bo
        # inaczej punkt dostaje przepisanie polecenia, nie odpowiedź.
        text = "\n".join(ln for ln in (text or "").splitlines()
                         if not ln.strip().startswith("[Język:"))
        try:
            score, detail = task.evaluator(text, "")
        except _ToolchainMissing as exc:
            # brak narzędzia (node/git/kotlinc) to wina ŚRODOWISKA, nie modelu —
            # zadanie ma trafić do „pominiętych”, a nie do porażek z zerem.
            raise LLMError(f"INFRASTRUKTURA: {exc}") from exc
        except Exception as exc:
            # BŁĄD EWALUATORA TO NIE ZERO MODELU.
            # Wcześniej zwracaliśmy tu `0.0, "blad evaluatora: ..."`, co znaczyło:
            # „model odpowiedział źle”. To fałszywy zer — ocena nigdy nie została
            # policzona. W przebiegach archiwalnych trafiło tak 4 zadania
            # (20261111-214702) i 7 zadań (20261112-045256), wszystkie `git-real-*`
            # i `git-*`: `preexec_fn is not supported on Windows platforms`
            # (błąd harnessu, naprawiony później w `sandbox._limits_kwargs`).
            # 11 zadań × waga → 0,23% i 0,39% wyniku policzone jako porażka modelu.
            # Teraz traktujemy to jak brak narzędzia: zadanie jest POMIJANE
            # i nie wchodzi do mianownika.
            # ALE NIE KAŻDY błąd ewaluatora jest winą środowiska. `RecursionError`
            # i `MemoryError` wywołuje PATOLOGICZNA ODPOWIEDŹ modelu (setki
            # niezamkniętych grup w regexie, monstrualny JSON) — to jest zła
            # odpowiedź i musi dać 0, a nie zniknąć z mianownika. Sprawdzone:
            # „(”×900 w `basic-regex-cyfry` dawało POMINIĘTE zamiast 0,00.
            if isinstance(exc, (RecursionError, MemoryError)):
                return 0.0, f"odpowiedź wyczerpała zasoby ewaluatora: {type(exc).__name__}"
            raise LLMError(f"INFRASTRUKTURA: błąd ewaluatora: {type(exc).__name__}: {exc}") from exc

        return score, detail
    return 0.0, "brak evaluatora"



_ansi_re = __import__("re").compile(r"\x1b\[[0-9;]*m")


def _fmt_eta(seconds: float | None) -> str:
    """Szacowany czas do końca przebiegu: 45s / 12m 30s / 1h 05m."""
    if seconds is None or seconds != seconds or seconds == float("inf"):
        return "—"
    return _fmt_dur(seconds)


def _fmt_dur(seconds: float | None) -> str:
    """Czas w formie 12s / 3m 05s / 1h 07m."""
    if seconds is None:
        return "—"
    seconds = max(0, int(round(seconds)))
    if seconds < 60:
        return f"{seconds}s"
    if seconds < 3600:
        return f"{seconds // 60}m {seconds % 60:02d}s"
    return f"{seconds // 3600}h {seconds % 3600 // 60:02d}m"


# Znaczniki zaliczenia: + pełny punkt, ± częściowy, - zero, ! błąd, ~ pominięte.
MARK_PASS, MARK_PART, MARK_FAIL = "+", "±", "-"

# Próg zaliczenia jednostkowego zadania. Wynik poniżej traktujemy jak ZERO:
# nie ma sensu doliczać 60% punktu za odpowiedź, która jest w większości zła.
# Wartość trzymamy w jednym miejscu — inaczej log, podsumowanie i raport
# policzyłyby co innego (ten błąd już raz wystąpił przy średniej narastającej).
#
# 2/3, nie 1/2: przy 50% zadanie z PONAD POŁOWĄ błędów liczyło się jako zaliczone,
# a przy wielogrupowych `must_have` (np. 3 z 5 trafionych grup) dawało pełny
# punkt mimo braku dwóch kluczowych pojęć. 67% wymaga trafienia większości grup
# z zapasem — 3/5 = 60% już nie wystarcza, 4/5 = 80% tak.
PASS_THRESHOLD = 2 / 3


# ---------------------------------------------------------------- wagi poziomów
# Wynik jakościowy NIE jest już średnią arytmetyczną: zadanie ultra trudne waży
# więcej niż banalne. Skala wagi 1..4 (B=1, E=1.5, M=2, H=3, V=3.5, U=4), a do
# wyniku wchodzi PIERWIASTEK wagi — świadoma decyzja, nie liniowość:
#
#   * liniowo (w=4 dla U, w=1 dla B) daje stosunek 4:1 na jednym zadaniu, więc
#     model, który zawali wszystkie U, ale zaliczy B, wychodzi z sensownym
#     wynikiem — dokładnie odwrotnie niż chcemy mierzyć,
#   * pierwiastek daje 2:1, ale nadal rośnie z każdym poziomem i utrzymuje
#     proporcję 4:2.25:1.44:1 między U a B,
#   * dodatkowo waga NIE może zdominować całości: przy 1097 zadaniach U jest
#     ~100, więc liniowe 4× dałoby im ~27% wpływu mimo 9% udziału — pierwiastek
#     daje ~18%, czyli mocniej niż udział, ale bez przewrotu.
#
# `PASS_THRESHOLD` działa PRZED wagą: częściowa odpowiedź poniżej progu to 0,
# więc waga nie nagradza „prawie dobrze” na trudnym zadaniu.
LEVEL_WEIGHT = {1: 1.0, 2: 1.5, 3: 2.0, 4: 3.0, 5: 3.5, 6: 4.0}


def level_weight(level: int | None) -> float:
    """Waga poziomu (1..4); nieznany poziom traktujemy jak M — neutralnie."""
    return LEVEL_WEIGHT.get(int(level or 3), 2.0)


def weight_factor(level: int | None) -> float:
    """Czynnik wchodzący do wyniku: PIERWIASTEK wagi poziomu.

    Brak poziomu (None/0) to zapis historyczny bez informacji o trudności —
    wtedy waga musi być neutralna (1.0), inaczej stare rekordy i testy
    dostawałyby po cichu mnożnik √2 „średniego” poziomu.
    """
    if not level:
        return 1.0
    # `int(...)`: pliki wyników mają czasem `"level": "2"`. `"2"` działało
    # przez przypadek (dict ma klucz "2" i klucz 2 osobno — wynik był NEUTRALNY
    # zamiast √2), a `"x"` rzucało `ValueError` i kładło całe podsumowanie.
    try:
        level = int(level)
    except (TypeError, ValueError):
        return 1.0
    if level <= 0:
        return 1.0
    return level_weight(level) ** 0.5


def _level_of(rec: dict) -> int:
    """`level` rekordu jako liczba całkowita — `"2"`/`null`/brak → 0."""
    try:
        return int(rec.get("level") or 0)
    except (TypeError, ValueError):
        return 0


def _score_of(rec: dict) -> float:
    """`score` rekordu jako liczba — odpornie na pliki z innego formatu.

    Pliki wyników bywają pisane ręcznie albo przez starsze wersje: `"score": "0.5"`,
    `null`, brak pola. Wszystkie porównania progowe muszą przejść przez to,
    bo `"0.5" >= 0.999` rzuca `TypeError` i wywala całe podsumowanie.
    """
    try:
        return float(rec.get("score") or 0.0)
    except (TypeError, ValueError):
        return 0.0


def effective_score(score: float | None, level: int | None = None) -> float:
    """Ocena zadania po progu i po wadze poziomu.

    Bez `level` zwraca zachowanie historyczne (waga 1) — dzięki temu stare
    wywołania i testy nie zmieniają znaczenia.
    """
    # `float(...)` PRZED porównaniem: pliki wyników pisane ręcznie albo przez
    # starsze wersje mają czasem `"score": "0.5"`. Wcześniej leciał
    # `TypeError: '>=' not supported between instances of 'str' and 'float'`
    # i wywalało CAŁE podsumowanie przebiegu.
    try:
        score = float(score or 0.0)
    except (TypeError, ValueError):
        score = 0.0
    wynik = score if score >= PASS_THRESHOLD else 0.0
    return wynik * weight_factor(level) if level else wynik


def score_pct(records: list[dict]) -> float:
    """JEDEN wzór na wynik procentowy — 100 × (punkty ważone / możliwe ważone).

    Wszystkie miejsca, które pokazują „procent”, muszą wołać tę funkcję: wiersz
    postępu, podsumowanie na ekranie, `summarize` i raport. Wcześniej wiersz
    postępu liczył średnią WAŻONĄ, choć opisywał ją jako „suma ocen / liczba zadań”,
    a `summarize` zwracał surowe `score`/`max` obok ważonego `pct` — trzy liczby,
    jedna nazwa „wynik”. `records` bez `error=True` (błędy nie wchodzą do mianownika).
    """
    answered = [r for r in records if not r.get("error")]
    mozliwe = sum(weight_factor(r.get("level")) for r in answered)
    if not mozliwe:
        return 0.0
    punkty = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    # Dwa miejsca, nie jedno: przy jednym 2/3 wypadało jako „66.70%”, więc
    # log i podsumowanie pokazywały 66,70% tam, gdzie naprawdę jest 66,67%.
    return round(100.0 * punkty / mozliwe, 2)


def weighted_pct(records: list[dict]) -> tuple[float, float, float]:
    """Wynik ważony: (procent, suma punktów, suma możliwych).

    W mianowniku są także zadania NIEZALICZONE — inaczej model, który pominął
    najtrudniejsze zadania, miałby zawyżony wynik.
    """
    punkty = sum(effective_score(r.get("score"), r.get("level")) for r in records)
    mozliwe = sum(weight_factor(r.get("level")) for r in records)
    return (100.0 * punkty / mozliwe if mozliwe else 0.0), punkty, mozliwe
MARK_ERR, MARK_SKIP = "!", "~"
COLOR = {
    MARK_PASS: "\033[92m",     # zielony
    MARK_PART: "\033[93m",     # żółty
    MARK_FAIL: "\033[91m",     # czerwony
    MARK_ERR: "\033[95m",      # magenta
    MARK_SKIP: "\033[90m",     # szary
}
RESET = "\033[0m"

# Kolory poziomów trudności — gradient od „spokojnego" do „alarmowego".
# Dobór nie jest przypadkowy: B/E to zieleń i turkus („model to potrafi”),
# M/H żółć i pomarańcz („tu się zaczyna robota”), V/U czerwień i magenta
# („tu modele padają”). Dzięki temu łamią się one w tym samym miejscu,
# w którym łamie się wynik — na H/V.
LEVEL_COLOR = {
    "B": "\033[92m",   # jasny zielony
    "E": "\033[36m",   # turkus / cyjan
    "M": "\033[93m",   # żółty
    "H": "\033[38;5;208m",   # pomarańcz (256 kolorów; fallback niżej)
    "V": "\033[91m",   # czerwony
    "U": "\033[95m",   # magenta
}
LEVEL_COLOR_FALLBACK = {
    "H": "\033[33m",   # gdy terminal nie zna 256 kolorów — zwykły żółty
}


def _level_paint(letter: str) -> str:
    """Koloruje literę poziomu. W razie braku kolorów zwraca literę bez zmian."""
    if not _use_color():
        return letter
    code = LEVEL_COLOR.get(letter)
    if not code:
        return letter
    if letter == "H" and not _supports_256():
        code = LEVEL_COLOR_FALLBACK["H"]
    return f"{code}{letter}{RESET}"


def _supports_256() -> bool:
    """Czy terminal obsługuje 256 kolorów (Windows Terminal tak, stare cmd nie)."""
    term = (os.environ.get("TERM") or "").lower()
    if os.environ.get("COLORTERM"):
        return True
    if os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM"):
        return True                      # Windows Terminal / VS Code / iTerm
    return "256" in term or term.startswith(("xterm", "screen", "tmux"))

# Kolumna `test` = wynik TEGO zadania (+, ± NN%, -, !, ~),
# kolumna `wynik` = ocena modelu ze WSZYSTKICH ukończonych zadań (średnia narastająca).
# Jedno źródło prawdy dla szerokości: nagłówek i wiersze buduje TA SAMA lista.
# Wcześniej nagłówek i wiersz miały szerokości wpisane osobno i „wynik śr” (8 znaków)
# przekraczał założone 7 — nagłówek był o znak dłuższy od danych i tabela się rozjeżdżała.
def _ansi_pad(text: str, width: int, align: str = "<") -> str:
    """Dopełnia tekst do `width` licząc WIDOCZNE znaki, nie kody ANSI.

    Bez tego `f"{kolorowany_tekst:<5}"` liczy sekwencje \x1b[92m i \x1b[0m jako znaki;
    kolumna robi się szersza niż nagłówek i cała tabela się rozjeżdża (dokładnie ten
    błąd zgłosił użytkownik: brak odstępu i wyrównania przy `test`).
    """
    visible = _ansi_re.sub("", text)
    pad = max(0, width - len(visible))
    if align == ">":
        return " " * pad + text
    if align == "^":
        left = pad // 2
        return " " * left + text + " " * (pad - left)
    return text + " " * pad


def _use_color() -> bool:
    """Kolory tylko na prawdziwym terminalu — do pliku logu i w testach leci czysty tekst.

    Na Windows 10+ ANSI działa po włączeniu trybu VT; starsze konsole (i cmd.exe bez
    tej flagi) pokazywałyby `←[92m` zamiast koloru, więc sprawdzamy system i terminal.
    """
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("FORCE_COLOR"):
        return True
    if os.name == "nt" and not os.environ.get("WT_SESSION") and not os.environ.get("TERM_PROGRAM"):
        return False          # stara konsola Windows bez obsługi ANSI
    try:
        return sys.stdout.isatty()
    except Exception:
        return False


def _mark(record: dict | None) -> str:
    if not record:
        return " "
    detail = str(record.get("detail") or "")
    if detail.startswith("POMINIĘTO"):
        return MARK_SKIP
    if record.get("error"):
        return MARK_ERR
    score = record.get("score") or 0.0
    # Próg PASS_THRESHOLD: poniżej 67% nie ma „częściowego sukcesu” — to porażka.
    # Dzięki temu czerwony w logu == zero w wyniku całkowitym (spójność wizualna).
    if score < PASS_THRESHOLD:
        return MARK_FAIL
    if score >= 0.999:
        return MARK_PASS
    return MARK_PART


# Szerokość kolumny „#” musi pomieścić: index/total + spację + 3 znaki procentu.
# Liczymy ją z liczby ZADAŃ w rejestrze (z zapasem 10×), bo `_progress_render`
# obcina komórki do szerokości — przy 760+ zadaniach 12 znaków już nie wystarczało
# i początek wiersza ucinał się do „1352/1455  9”.
def _szerokosc_numeru() -> int:
    try:
        from .tasks import TASKS

        n = len(TASKS) or 999
    except Exception:            # import w trakcie rejestracji
        n = 999
    d = len(str(n * 10))
    return 2 * d + 1 + 4       # index/total + spacja + „100%”


PROGRESS_COLUMNS = [
    ("#", _szerokosc_numeru(), ">"),
    ("poz", 3, "^"),
    ("zadanie", 24, "<"),
    ("dziedzina", 12, "<"),
    ("test", 7, "^"),
    ("wynik śr", 9, ">"),
    ("tok/s", 8, ">"),     # realny Bielik: 26.4; artefakty atrapy: 6 cyfr — musi się mieścić
    ("tok wy", 6, ">"),    # `123` dokładne / `~7` oszacowane / `—` brak
    ("czas", 6, ">"),
    ("łącznie", 7, ">"),
    ("ETA", 8, ">"),
]


def _progress_render(cells: list[str]) -> str:
    """Składa wiersz z komórek według PROGRESS_COLUMNS.

    Każda komórka jest **obcinana** do swojej szerokości i dopełniana do niej, więc
    wiersz ma zawsze tyle samo znaków co nagłówek — niezależnie od długości danych.
    Bez obcinania jeden długi klucz zadania rozjeżdżałby całą tabelę.
    """
    import re as _re

    out = []
    for text, (_, width, align) in zip(cells, PROGRESS_COLUMNS):
        text = str(text)
        visible = _ansi_re.sub("", text)
        if len(visible) > width:
            codes = _ansi_re.findall(text)
            body = visible[:width]
            if codes:
                # zachowaj kolor: pierwszy kod przed treścią, reset po niej.
                # Wcześniej sklejałem WSZYSTKIE kody na początek (kolor+reset+treść),
                # przez co reset gasił kolor, zanim tekst się pojawił.
                kolor = codes[0] if codes[0] != RESET else ""
                text = f"{kolor}{body}{RESET}" if kolor else body
            else:
                text = body
        out.append(_ansi_pad(text, width, align))
    return "  " + "  ".join(out)


PROGRESS_HEADER = _progress_render([label for label, _, _ in PROGRESS_COLUMNS])


def _progress_header() -> None:
    """Nagłówek kolumn — raz na starcie i cyklicznie z `_progress_line`."""
    print(PROGRESS_HEADER, flush=True)


def _progress_line(index: int, total: int, task, records: list[dict],
                   t_start: float, csum_sq: float, last: dict | None = None,
                   header_every: int = 25, eta_model=None) -> None:
    """Jedna linia na UKOŃCZONE zadanie (drukowana po jego wykonaniu).

    Kolumny: numer, poziom (litera), klucz, dziedzina, **wynik testu** (+, ±, -, !, ~),
    **ocena modelu w %**, tok/s TEGO zadania, tokeny, czas.

    Kolejność ma znaczenie: wcześniejsza wersja drukowała wiersz PRZED uruchomieniem
    zadania, więc kolumny `test`/`tok/s` opisywały zadanie poprzednie, a pierwszy
    wiersz był pusty. Teraz wiersz powstaje po ocenie i dotyczy tego samego zadania.
    """
    from .tasks import level_letter

    done = [r for r in records if not r.get("error")]
    errs = len(records) - len(done)
    # narastająca ocena modelu — ta sama definicja co w summarize(): suma ocen /
    # liczba ukończonych zadań (błędy infrastruktury nie liczą się do mianownika)
    incl = score_pct(done) if done else None       # ten sam wzór co summarize()
    elapsed = time.perf_counter() - t_start
    color = _use_color()

    # nagłówek cyklicznie: co `header_every` UKOŃCZONYCH zadań (nie co indeks),
    # bo wiersz drukujemy po wykonaniu — inaczej ostatni wiersz wypadałby bez nagłówka
    if index <= total and len(records) > 1 and (len(records) - 1) % max(1, header_every) == 0:
        print("", flush=True)
        print(PROGRESS_HEADER, flush=True)

    if index > total or task is None:            # linia domykająca
        avg = score_pct(done) if done else None
        print("  " + "─" * 116, flush=True)
        print(f"  [{total}/{total}]  ukończono"
              + (f"  |  średnia {avg:.2f}%" if avg is not None else "")
              + f"  |  {_fmt_dur(elapsed)}"
              + (f"  |  błędów: {errs}" if errs else ""), flush=True)
        return

    lvl = getattr(task, "level", 0) or 0
    letter = _level_paint(level_letter(lvl))
    mark = _mark(last)
    rec = last or {}
    score = rec.get("score")

    # Kolumna „test”: wynik TEGO zadania. Procent tylko przy częściowym — przy `+`
    # i `-` sam znak wystarcza, a „+ 100%” to szum w każdej linii.
    # Kolumna „wynik śr.”: **średnia narastająca ze wszystkich ukończonych zadań**.
    # Rekordy z error=True nie wchodzą do mianownika — identycznie jak w summarize(),
    # żeby ostatni wiersz zgadzał się z podsumowaniem przebiegu co do 0,1%.
    if score is not None and 0 < (score or 0) < PASS_THRESHOLD:
        # częściowo poprawna, ale poniżej progu: pokazujemy ile% (diagnostyka),
        # jednak wynik wchodzi do całości jako 0 i wiersz jest CZERWONY
        test_raw = f"<67% {100 * (score or 0):.0f}%"
    elif mark == MARK_PART:
        test_raw = f"± {100 * (score or 0):.0f}%"
    else:
        test_raw = mark
    # Kolor nakładamy DOPIERO po dopełnieniu do szerokości — inaczej ANSI psuje wyrównanie.
    test_txt = f"{COLOR[mark]}{test_raw}{RESET}" if (color and mark in COLOR) else test_raw

    if incl is not None:
        wynik_txt = f"{incl:.2f}%"            # narastająca ocena modelu, 2 miejsca (także 0.00%!)
    else:
        wynik_txt = "—"                        # nic jeszcze nie ukończono

    tps = rec.get("decode_tps")
    tok = rec.get("tokens_out")
    wall = rec.get("wall_s")

    # ── czas łączny i ETA ────────────────────────────────────────────────
    walls = [r.get("wall_s") for r in records if r.get("wall_s") is not None]
    total_s = sum(walls)
    left = max(0, total - index)

    # ETA liczone z MODELU KOSZTU, nie z „średniej z tego, co już poszło”.
    # Stara metoda (średnia × ile zostało) myliła przy nierównej kolejności:
    # na starcie trafiały się same tanie zadania → ETA zaniżona, pod koniec
    # (blok C/C++ i SQL) → ETA zawyżona. Tu mnożymy koszt POZOSTAŁYCH zadań
    # przez skalibrowane sekundy-na-jednostkę, więc zmiana rodzaju zadań
    # przesuwa obie strony ułamka i ETA się nie rozjeżdża.
    eta_s = eta_model.eta_s() if eta_model is not None else None
    if eta_s is None:
        # fallback (brak modelu): stara metoda, ale z zegara — nigdy nie „0”
        eta_s = (total_s / len(walls) * left) if walls else None
        if eta_s is None and elapsed > 0 and index:
            eta_s = elapsed / index * left

    # kolumna „#”: numer/total ORAZ procent ukończenia wszystkich zadań przebiegu,
    # np. `136/681  20%` — od razu widać, jak daleko jesteś w CAŁYM benchmarku
    pct_done = round(100.0 * index / total) if total else 0
    # Szerokość kolumny MUSI wystarczyć na pełny numer, bo `_progress_render` obcina
    # do `width` znaków: przy 1573 zadaniach i 12 znakach szerokości „1352/1573 100%”
    # (14 znaków) ucinało się do „1352/1455  9” — czyli pokazywało ZŁY numer i procent.
    # Dobieramy szerokość do `total`, a nie odwrotnie.
    num_txt = f"{index:>{len(str(total))}}/{total:<{len(str(total))}} {pct_done:>3}%"

    # tokeny: `123` = dokładne z serwera, `~7` = oszacowane (serwer nie podał usage),
    # `—` = brak danych. Rozróżnienie ma znaczenie: oszacowanie to liczba fragmentów SSE,
    # a nie tokenów modelu — może być zawyżone nawet kilkukrotnie.
    if tok is None:
        tok_txt = "—"
    elif rec.get("tokens_estimated"):
        tok_txt = f"~{tok}"
    else:
        tok_txt = str(tok)

    print(_progress_render([
        num_txt,
        letter,
        task.key[:24],
        task.domain[:12],
        test_txt,
        wynik_txt,
        (f"{tps:.1f}" if tps is not None else "—"),
        tok_txt,
        _fmt_dur(wall),
        _fmt_dur(total_s),
        (_fmt_eta(eta_s) if left else "—"),
    ]), flush=True)


def _print_run_summary(records: list[dict], elapsed_s: float) -> None:
    """Podsumowanie po przebiegu: wydajność, tokeny, czas i rozbicie na dziedziny/poziomy.

    To jest miejsce na „ETA” i „średnią” — w logu wierszowym tylko by się powtarzały.
    """
    from .tasks import level_letter, level_name

    answered = [r for r in records if not r.get("error")]
    if not answered:
        print("  Brak zaliczonych odpowiedzi — nie ma czego podsumować.", flush=True)
        return

    # wagi poziomów: trudniejsze zadania ważą więcej (pierwiastek wagi)
    # `.get()` — ta funkcja jest wołana także na rekordach Z PLIKU, gdzie pola
    # mogą brakować (`KeyError: 'score'` kładł całe podsumowanie).
    suma = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    mozliwe = sum(weight_factor(r.get("level")) for r in answered)
    pct = 100.0 * suma / mozliwe if mozliwe else 0.0
    suma_bez_wag = sum(effective_score(r.get("score")) for r in answered)
    # `passed`/`partial`/`failed` to kubełki PO PROGU: ± oznacza >= 67%, ale < 100%
    # Normalizacja jak w `effective_score`: „0.999" w pliku to nie błąd, tylko inny zapis.
    _s = _score_of
    passed = sum(1 for r in answered if _s(r) >= 0.999)
    partial = sum(1 for r in answered if PASS_THRESHOLD <= _s(r) < 0.999)
    failed = len(answered) - passed - partial
    errs = sum(1 for r in records if r.get("error") and not str(r.get("detail", "")).startswith("POMINIĘTO"))
    skips = sum(1 for r in records if str(r.get("detail", "")).startswith("POMINIĘTO"))

    tok_in = sum(int(r.get("tokens_in") or 0) for r in records)
    tok_out = sum(int(r.get("tokens_out") or 0) for r in records)
    n_in = sum(1 for r in records if r.get("tokens_in") is not None)
    tps = [r["decode_tps"] for r in answered if r.get("decode_tps")]
    avg_tps = sum(tps) / len(tps) if tps else None
    med_tps = median(tps) if tps else None
    tps_out = (tok_out / elapsed_s) if elapsed_s > 0 else None

    print("", flush=True)
    print("  " + "═" * 76, flush=True)
    print("  PODSUMOWANIE PRZEBIEGU (szczegóły modelu — tabela porównawcza na końcu)", flush=True)
    print("  " + "═" * 76, flush=True)
    # Jedna definicja: `score`/`max` = sumy WAŻONE, `pct` = 100·score/max.
    # „Ocena (zwykla)” zostaje jako wiersz PORÓWNAWCZY (bez wag poziomów),
    # żeby dało się zestawić wynik z archiwalnymi przebiegami.
    print(f"  Ocena (wazona):   {pct:.2f}%   ({suma:.2f} / {mozliwe:.2f} pkt)", flush=True)
    print(f"  Ocena (bez wag):  {100.0 * suma_bez_wag / len(answered):.2f}%"
          f"   ({suma_bez_wag:.2f} / {len(answered)} zad.)", flush=True)
    print(f"  Zaliczone:        + {passed}    ± {partial}    - {failed}"
          + (f"    ! {errs}" if errs else "") + (f"    ~ {skips}" if skips else ""), flush=True)
    print("", flush=True)
    print("  Wydajność", flush=True)
    print(f"    średnia generacji:  {(f'{avg_tps:.1f}' if avg_tps else '—')} tok/s"
          f"   (mediana {f'{med_tps:.1f}' if med_tps else '—'} tok/s)", flush=True)
    print(f"    efektywne:          {(f'{tps_out:.1f}' if tps_out else '—')} tok/s"
          f"   (wszystkie wyjściowe / cały czas)", flush=True)
    print(f"    tokeny wejściowe:   {tok_in:,}".replace(",", " ")
          + (f"   (z {n_in}/{len(records)} zadań)" if n_in < len(records) else ""), flush=True)
    print(f"    tokeny wyjściowe:   {tok_out:,}".replace(",", " "), flush=True)
    ttft = [r["ttft_s"] for r in answered if r.get("ttft_s")]
    if ttft:
        print(f"    TTFT:               średnio {sum(ttft) / len(ttft):.2f} s, "
              f"mediana {median(ttft):.2f} s", flush=True)
    print(f"    czas łączny:        {_fmt_dur(elapsed_s)}"
          f"   ({elapsed_s / len(answered):.1f} s / zadanie)", flush=True)

    # dziedziny
    aggr: dict[str, dict] = {}
    for r in answered:
        d = aggr.setdefault(r.get("domain") or "?", {"score": 0.0, "n": 0, "tok_out": 0, "tps": [], "wall": 0.0})
        d["score"] += effective_score(r.get("score"), r.get("level"))
        d["mozliwe"] = d.get("mozliwe", 0.0) + weight_factor(r.get("level"))
        d["n"] += 1
        d["tok_out"] += int(r.get("tokens_out") or 0)
        d["wall"] += r.get("wall_s") or 0
        if r.get("decode_tps"):
            d["tps"].append(r["decode_tps"])
    print("", flush=True)
    print("  Dziedziny (posortowane po ocenie malejąco)", flush=True)
    print(f"    {'dziedzina':<17} {'ocena':>8}  {'zadań':>5}  {'tok/s':>6}  {'tok wyj':>8}  {'czas':>7}",
          flush=True)
    for dom, d in sorted(aggr.items(), key=lambda kv: -kv[1]["score"] / kv[1]["n"]):
        sr = 100.0 * d["score"] / d["mozliwe"] if d["mozliwe"] else 0.0
        mtps = sum(d["tps"]) / len(d["tps"]) if d["tps"] else None
        print(f"    {dom:<17} {sr:>7.2f}%  {d['n']:>5}  "
              f"{(f'{mtps:.1f}' if mtps else '—'):>6}  {d['tok_out']:>8,}  {_fmt_dur(d['wall']):>7}"
              .replace(",", " "), flush=True)

    # poziomy trudności
    lv: dict[int, dict] = {}
    for r in answered:
        k = _level_of(r)
        e = lv.setdefault(k, {"score": 0.0, "n": 0, "tok_out": 0, "wall": 0.0})
        e["score"] += effective_score(r.get("score"), r.get("level"))
        e["mozliwe"] = e.get("mozliwe", 0.0) + weight_factor(r.get("level"))
        e["n"] += 1
        e["tok_out"] += int(r.get("tokens_out") or 0)
        e["wall"] += r.get("wall_s") or 0
    print("", flush=True)
    print("  Poziomy trudności", flush=True)
    print(f"    {'poz':<3} {'nazwa':<12} {'ocena':>8}  {'zadań':>5}  {'zaliczone':>9}  {'tok wyj':>8}",
          flush=True)
    for k in sorted(lv):
        e = lv[k]
        sr = 100.0 * e["score"] / e["mozliwe"] if e["mozliwe"] else 0.0
        zal = sum(1 for r in answered if _level_of(r) == k and _s(r) >= 0.999)
        print(f"    {level_letter(k):<3} {level_name(k):<12} {sr:>7.2f}%  {e['n']:>5}  "
              f"{zal:>4}/{e['n']:<4}  {e['tok_out']:>8,}".replace(",", " "), flush=True)
    print("  " + "═" * 76, flush=True)


def _run_one_task(client: LLMClient, model, settings, task, *,
                  cs_compile: bool, max_tokens_cap: int, concurrency: int = 1) -> dict:
    """Wykonuje JEDNO zadanie i zwraca rekord. Bez drukowania, bez stanu wspólnego.

    Wydzielone z `run_quality`, żeby tryb równoległy mógł wołać to samo w wątkach.
    Funkcja jest czysta: nie dotyka `records`, nie liczy średnich, nic nie drukuje —
    wszystkie decyzje (próg błędów, kolejność, ekran) podejmuje wołający.
    """
    # ── WADA #73 + #86: JEDNA definicja limitu ──
    # `Settings.max_tokens_quality` to limit GLOBALNY przebiegu; dawniej go
    # ignorowano, a rekord zapisywał `task.max_tokens` (deklarację) zamiast
    # wartości wysłanej do serwera. Teraz `effective_max_tokens()` jest
    # współdzielona z `runspec.build_runspec()`, więc zapisany RunSpec nie
    # może kłamać o „exact submitted limits" (ocena zewnętrzna, P1).
    from .runspec import effective_max_tokens
    max_tokens = effective_max_tokens(task, settings, max_tokens_cap)
    # ile NAPRAWDĘ wysłano — to trafia do rekordu (patrz niżej)
    efektywny = max_tokens

    # KAZDE zadanie startuje od czystego kontekstu: nowa rozmowa (tylko system+user),
    # wyczyszczone sloty/KV cache po stronie serwera, brak cache'owania promptu.
    #
    # UWAGA NA `--jobs > 1`: `reset_context()` czyści stan GLOBALNY serwera
    # (slot + KV cache). Wywołane w wątku B, gdy wątek A właśnie generuje,
    # kasuje kontekst A w połowie — a `cache_prompt: false` wymusza ponowne
    # przetworzenie CAŁEGO promptu A (czyli podwójny koszt prefllu).
    # Zmierzone: 6 zadań startujących co 0,15 s → 5 z 6 resetów trafiło
    # w cudze generowanie.
    # W trybie równoległym NIE czyścimy po stronie serwera. Izolację daje
    # konstrukcja zapytania: nowa rozmowa bez historii + `cache_prompt: false`
    # w samym żądaniu czatu, więc treść poprzedniego zadania nie wchodzi
    # do nowego. Kasowanie slotów jest wtedy nie tylko bezużyteczne, ale szkodliwe.
    cleared = False
    reset_unsupported = ""
    if getattr(settings, "reset_context_per_task", True):
        if concurrency > 1:
            reset_unsupported = (
                "tryb równoległy (--jobs > 1): czyszczenie slotów/KV cache pominięte — "
                "kasowałoby kontekst zadania generowanego równolegle; izolacja przez nową "
                "rozmowę i cache_prompt=false"
            )
        else:
            try:
                info = client.reset_context()
                cleared = bool(info.get("slots_erased") or info.get("cache_reset"))
                reset_unsupported = str(info.get("unsupported") or "")
            except Exception as exc:
                cleared = False
                reset_unsupported = f"błąd: {exc}"[:200]

    wspolne = {
        "key": task.key, "domain": task.domain, "title": task.title,
        "difficulty": task.difficulty, "level": getattr(task, "level", 0),
        "context_cleared": cleared,
        "context_reset_unsupported": reset_unsupported or None,
    }

    try:
        resp = client.chat(
            model.served_model_name,
            # B.3: `build_user_prompt()` dokleja na POCZĄTEK dyrektywę językową.
            # Bez niej modele (zwłaszcza chińskie) mieszają języki w odpowiedzi.
            # `task.prompt` zostaje nietknięty — to treść zadania i jej hash idzie
            # do manifestu; dyrektywa jest warstwą transportową.
            [{"role": "system", "content": task.system},
             {"role": "user", "content": build_user_prompt(task)}],
            max_tokens=max_tokens,
            temperature=settings.temperature,
            seed=settings.seed,
            stop=task.stop or None,
            json_schema=task.json_schema,
            stream=True,
            cache_prompt=False,
            clear_before=False,   # już wyczyszczone wyżej (jedno wywołanie na zadanie)
        )
    except LLMError as exc:
        # błąd infrastruktury (serwer/model), a NIE błędna odpowiedź
        return {**wspolne, "score": 0.0, "detail": f"BLAD: {exc}", "error": True,
                "_infra": "llm"}

    metryki = {
        # ile znaków odpowiedzi trafia do wyniku — `Settings.answer_chars` (BENCH_ANSWER_CHARS),
        # bo 1500 ucinało odpowiedzi H/V/U w połowie uzasadnienia (audyt 20261111)
        "answer": truncate(resp.text, int(getattr(settings, "answer_chars", 6000) or 6000)),
        "tokens_out": resp.out_tokens,
        "tokens_estimated": bool((resp.usage or {}).get("estimated")),
        "tokens_in": resp.prompt_tokens,
        "decode_tps": resp.decode_tps,
        "ttft_s": resp.ttft_s,
        "wall_s": round(resp.wall_s, 3),
        "finish_reason": resp.finish_reason,
        # limit uzyty dla TEGO zadania — bez niego raport nie wie, czy
        # `finish_reason == "length"` to sufit zadania, czy globalny limit modelu.
        # WADA #73: tu było `task.max_tokens` (deklaracja), a nie limit realnie
        # wysłany do serwera — rekord kłamał (999 vs 32).
        "max_tokens": efektywny,
        "max_tokens_budget": task.max_tokens,
        "max_tokens_cap": max_tokens_cap,
    }

    try:
        score, detail = _evaluate(task, resp.text, cs_compile=cs_compile)
    except LLMError as exc:
        if "INFRASTRUKTURA" in str(exc):
            # brak kompilatora = wina środowiska, nie modelu. Model ODPOWIEDZIAŁ,
            # więc zachowujemy tokeny, tok/s i czas — inaczej wiersz miał same „—”.
            return {**wspolne, **metryki, "score": 0.0,
                    "detail": f"POMINIĘTO: {exc}", "error": True, "_infra": "toolchain"}
        raise

    return {**wspolne, **metryki, "score": round(float(score), 3), "detail": detail,
            "reasoning_chars": len(resp.reasoning or ""),
            "static_eval": "statyczna" in (task.tags or [])}


def preflight_skips(tasks: list[Task] | None = None) -> dict[str, list[str]]:
    """Które zadania będą POMINIĘTE w tym środowisku — sprawdzane PRZED przebiegiem.

    Sens: przy braku kompilatora 21 zadań (C/C++/PostgreSQL) przechodzi przez model,
    pali tokeny i czas, a potem trafia do „pominiętych”. Lepiej powiedzieć to na
    starcie — z liczbą i powodem — niż tłumaczyć po przebiegu, dlaczego wynik ma
    mianownik mniejszy o 21. Zwraca {język: [klucze zadań]}.
    """
    from .native import toolchain_status
    from .native_ext import toolchain_status as ext_status

    try:
        stan = {**toolchain_status(), **ext_status()}
    except Exception:                      # brak modułu rozszerzeń nie blokuje preflightu
        stan = {}
    braki = {lang for lang, info in stan.items() if not info.get("ok")}
    if not braki:
        return {}
    wybrane = tasks if tasks is not None else get_tasks()
    wynik: dict[str, list[str]] = {}
    for t in wybrane:
        if t.kind in braki:
            wynik.setdefault(t.kind, []).append(t.key)
    return wynik


# Wyjątki, które znaczą „ŚRODOWISKO nie pozwoliło sprawdzić odpowiedzi”,
# a nie „model odpowiedział źle”. Zmierzone na Windows: antywirus/indeksator
# trzyma `answer.exe` tuż po kompilacji i uruchomienie dostaje
# `PermissionError: [WinError 5] Access is denied` (wada #65). Model nie ma
# z tym nic wspólnego — pytanie zostało zadane i odpowiedź przyszła.
_INFRA_EXCEPTIONS = (PermissionError, OSError, MemoryError)


# ── #87 (P2): STORAGE wydzielony do `localbench/result_store.py` ──
# `quality.py` wciąż udostępnia tę samą nazwę (`_zapisz_checkpoint`), więc
# `run_quality()`, testy i `resume` widzą identyczne API. To jest alias, nie
# kopia: jedna implementacja zapisu atomsowego dla checkpointu i RunSpecu.
from .result_store import zapisz_checkpoint as _zapisz_checkpoint


def _rekord_awarii(task, exc: BaseException) -> dict:
    """Rekord zadania, którego NIE UDAŁO SIĘ ocenić — bez zabijania przebiegu.

    Wspólna ścieżka dla trybu serialnego i równoległego (`run_quality`).
    Klasyfikacja ma znaczenie, bo od niej zależy mianownik wyniku:

      * `_infra="toolchain"` — środowisko zawiodło (PermissionError/OSError/
        MemoryError z kompilatora lub uruchamiania). Zadanie WYPADA z mianownika,
        tak jak brak kompilatora.
      * `_infra="llm"` — wszystko inne. Zostaje błędem modelu, bo nie umiemy
        wykazać, że to nie on.

    Wcześniej KAŻDY taki wyjątek szedł do `_infra="llm"`, więc awaria środowiska
    obniżała wynik modelu (a przy trzech pod rząd — przerywała przebieg).
    """
    infrastruktura = isinstance(exc, _INFRA_EXCEPTIONS)
    powód = f"{type(exc).__name__}: {exc}"
    return {
        "key": task.key, "domain": task.domain, "title": task.title,
        "difficulty": task.difficulty, "level": getattr(task, "level", 0),
        "score": 0.0,
        "detail": (f"POMINIĘTO: INFRASTRUKTURA (ocena niemożliwa): {powód}"
                   if infrastruktura else f"BLAD: {powód}"),
        "error": True,
        "_infra": "toolchain" if infrastruktura else "llm",
    }


def run_quality(
    client: LLMClient,
    model: ModelConfig,
    settings: Settings,
    categories: list[str] | None = None,
    keys: list[str] | None = None,
    domains: list[str] | None = None,
    cs_compile: bool = False,
    verbose: bool = False,
    max_tokens_cap: int = 2400,
    max_wall_s: float = 120.0,
    progress: bool = True,
    concurrency: int = 1,
    shuffle: bool = True,
    shuffle_seed: int | None = 42,
    checkpoint_path: str | None = None,
) -> dict:
    """Przebieg jakości. `concurrency > 1` wysyła kilka zadań naraz.

    UWAGA na pomiar: przy `concurrency > 1` tok/s i TTFT są ZANIŻONE, bo zadania
    dzielą jeden model i CPU — to miara przepustowości, nie szybkości pojedynczego
    zapytania. Do pomiaru wydajności służy warstwa `speed` (zawsze pojedynczo).
    """
    tasks = get_tasks(domains=domains or categories, keys=keys)
    if not tasks:
        raise ValueError("Brak zadan spelniajacych filtr.")

    # ── kolejność: równo rozłożony koszt (zob. `plan.interleave`) ────────────
    # Rejestr leży dziedzinami, a koszt zadania waha się 12× (polski 1,2 s,
    # androidsdk 15 s). Bez przemieszania ETA zaniża na starcie (tanie zadania)
    # i zawyża pod koniec, a przy `--jobs N` obciążenie jest nierówne.
    # `shuffle=False` zostawia kolejność rejestracji (do reprodukcji starych
    # wyników i do testów, które sprawdzają kolejność).
    if shuffle:
        tasks = interleave(tasks, seed=shuffle_seed)
    eta = EtaModel.build(tasks)

    concurrency = max(1, int(concurrency or 1))
    records: list[dict] = []
    model_errors = 0          # błędy MODELU/serwera (timeout, zerwane połączenie)
    infra_skips = 0           # POMINIĘCIA: brak kompilatora/node/PGlite — nie wina modelu
    slow_streak = 0
    partial_abort = ""
    przerwane_zadania: list[str] = []   # tryb równoległy: czego NIE wysłano (cancel)
    settings_allow_continue = bool(getattr(settings, "continue_on_errors", False))
    total = len(tasks)

    # ── WADA #86: JEDEN zamrożony, niezmienny RunSpec dla całego przebiegu ──
    # Ocena zewnętrzna (P1): checkpoint nie znał planowanych kluczy ani
    # tożsamości przebiegu, więc `resume` mogło cicho skleić wyniki dwóch
    # różnych modeli / konfiguracji / wersji rubryk. RunSpec powstaje TU,
    # z listy `tasks` PO filtrach i PO `interleave()` — czyli dokładnie
    # w kolejności, w jakiej zapytania pójdą do serwera. Zawiera też
    # dokładne prompty, limity i parametry (provenance, nie odtwarzanie
    # z aktualnego rejestru przy czytaniu starego pliku).
    from .runspec import (SCHEMA_VERSION, STANY, build_runspec, initial_states,
                          runspec_path_for, save_runspec, state_for_record)
    spec = build_runspec(
        model=model, settings=settings, tasks=tasks, cs_compile=cs_compile,
        max_tokens_cap=max_tokens_cap, concurrency=concurrency,
        shuffle=shuffle, shuffle_seed=shuffle_seed,
    )
    states = initial_states(spec)
    runspec_path = runspec_path_for(checkpoint_path, spec) if checkpoint_path else None
    if runspec_path:
        # Pełny RunSpec (~1,5 MB przy 1786 zadaniach) zapisujemy RAZ na przebieg,
        # nie po każdym zadaniu — checkpoint niesie tylko `run_spec_id`.
        save_runspec(spec, runspec_path)

    t_start = time.perf_counter()
    csum_sq = 0.0
    if progress and tasks:
        _progress_header()

    _zapis_lock = threading.Lock()   # tryb równoległy pisze z wielu wątków
    # nazwa modelu do checkpointu: `ModelConfig` ma `.served_model_name`, ale
    # checkpoint ma być czytelny także dla plików z `model.name`.
    _nazwa_modelu = str(getattr(model, "served_model_name", None)
                        or getattr(model, "name", None) or "?")

    def _zapis(index: int, task, rec: dict) -> None:
        """Wspólna ścieżka zapisu rekordu + wiersz logu (po wykonaniu zadania)."""
        nonlocal csum_sq
        if not rec.get("error"):
            csum_sq += rec["score"] * rec["score"]
        # kalibracja ETA: zadanie zeszło z „zostało”, a jego czas uczy model,
        # ile sekund kosztuje jednostka kosztu. Uczą się też POMINIĘCIA —
        # inaczej po bloku bez kompilatora ETA nadal liczyłaby to zadanie.
        eta.update(task_cost(task), rec.get("wall_s"))
        # Jawny stan końcowy: scored / error / skipped. Zadania jeszcze
        # nie wysłane zostają `pending`, a te w locie `running` — dzięki temu
        # przerwany przebieg nie udaje, że plan był krótszy (#72).
        states[task.key] = state_for_record(rec)
        rec["_pozycja"] = index          # tylko do sortowania, usuwane przed zapisem
        records.append(rec)
        # Wada #67: wynik był zapisywany DOPIERO po całej warstwie. Gdy jedno
        # zadanie rzuciło `PermissionError` (Windows), 22 już ocenione odpowiedzi
        # przepadały — w pliku zostawało `"quality": {}`, czyli zero rekordów.
        # Zapis po KAŻDYM zadaniu: przerwany przebieg traci co najwyżej ostatnie.
        if checkpoint_path:
            _zapisz_checkpoint(checkpoint_path, records, total, _nazwa_modelu, model_errors,
                               infra_skips, partial_abort, spec=spec, states=states,
                               runspec_path=runspec_path)
        if progress:
            _progress_line(index, total, task, records, t_start, csum_sq, last=rec,
                           eta_model=eta)

    try:
        if concurrency == 1:
            for index, task in enumerate(tasks, 1):
                states[task.key] = "running"
                # Wada #65: w trybie SERIALNYM `_run_one_task` nie było w try/except —
                # wyjątek z ewaluatora (np. `PermissionError` na Windows, gdy
                # antywirus trzyma `answer.exe`, albo `OSError` przy braku miejsca)
                # przerywał CAŁĄ warstwę jakości. W trybie równoległym `fut.result()`
                # był w try, więc ten sam błąd dawał rekord. Serial jest domyślny,
                # więc najczęstsza konfiguracja była najsłabiej chroniona.
                try:
                    rec = _run_one_task(client, model, settings, task,
                                        cs_compile=cs_compile, max_tokens_cap=max_tokens_cap)
                except Exception as exc:          # noqa: BLE001 — nie zabijamy przebiegu
                    rec = _rekord_awarii(task, exc)
                if rec.get("_infra") == "llm":
                    model_errors += 1
                    slow_streak += 1
                    if slow_streak >= 3 and not settings_allow_continue:
                        partial_abort = (f"Przerwano po {slow_streak} kolejnych błędach modelu "
                                         f"(ostatni: {rec['detail']})")
                        states[task.key] = state_for_record(rec)
                        break
                elif rec.get("_infra") == "toolchain":
                    # brak narzędzia to NIE „zadanie bez odpowiedzi”: model odpowiedział,
                    # a my nie mamy czym sprawdzić. Liczymy osobno, bo komunikat
                    # „N zadań bez odpowiedzi (błąd serwera/timeout)” był nieprawdziwy
                    # i mylił się co do przyczyny (przebieg 20261111: 21 takich zadań,
                    # w tym 10×C, 8×C++, 3×PostgreSQL, wszystkie z pełną odpowiedzią).
                    infra_skips += 1
                else:
                    slow_streak = 0
                rec.pop("_infra", None)
                _zapis(index, task, rec)
        else:
            # ── tryb równoległy ────────────────────────────────────────────────
            # Rekordy zapisujemy w kolejności ZADAŃ (nie ukończenia), żeby log i raport
            # były deterministyczne mimo niedeterministycznego czasu odpowiedzi.
            from concurrent.futures import CancelledError, ThreadPoolExecutor, as_completed

            # `pozycja` = numer zadania w `tasks`; sortujemy po nim na końcu, bo
            # `records` zapełnia się w kolejności UKOŃCZENIA (niedeterministycznej).
            # Bez sortowania raport z `--jobs 2` miał inną kolejność niż z `--jobs 1`,
            # więc dwa przebiegi tego samego modelu nie dały się porównać wiersz po
            # wierszu (diff pokazywał setki pozornych zmian). Komentarz niżej
            # obiecywał determinizm, ale `wyniki` nigdy nie było wypełniane.
            przerwano = False
            with ThreadPoolExecutor(max_workers=concurrency, thread_name_prefix="lb-worker") as pula:
                def _uruchom(t):
                    with _zapis_lock:
                        states[t.key] = "running"
                    return _run_one_task(client, model, settings, t,
                                         cs_compile=cs_compile, max_tokens_cap=max_tokens_cap,
                                         concurrency=concurrency)

                przyszle = {pula.submit(_uruchom, task): (i, task)
                            for i, task in enumerate(tasks, 1)}
                for fut in as_completed(przyszle):
                    i, task = przyszle[fut]
                    try:
                        rec = fut.result()
                    except CancelledError:
                        # ANULOWANE to nie błąd modelu. `cancel()` wywołujemy sami po
                        # przekroczeniu progu błędów; wcześniej taki future trafiał do
                        # `except Exception`, dostawał `_infra="llm"` i ZAWYŻAŁ
                        # `model_errors` (czyli „model zawiódł” na zadaniu, którego
                        # nawet nie wysłano). Nie zapisujemy go też do `wyniki` —
                        # zadanie nie zostało wykonane, więc nie ma czego oceniać.
                        przerwane_zadania.append(task.key)
                        continue
                    except Exception as exc:              # noqa: BLE001 — nie zabijamy przebiegu
                        rec = _rekord_awarii(task, exc)
                    if rec.get("_infra") == "llm":
                        model_errors += 1
                    elif rec.get("_infra") == "toolchain":
                        infra_skips += 1
                    rec.pop("_infra", None)
                    # WYPISZ NA BIEŻĄCO. Wcześniej wiersz powstawał dopiero w pętli
                    # „po wszystkich zadaniach” niżej — więc przy `--jobs 2` ekran stał
                    # na nagłówku przez CAŁY przebieg (godziny przy 1455 zadaniach),
                    # a potem wysypywał wszystkie wiersze naraz. Rekord i tak ląduje
                    # w `wyniki[i]`, żeby kolejność w pliku była deterministyczna;
                    # tutaj tylko raportujemy postęp.
                    with _zapis_lock:
                        _zapis(i, task, rec)
                    if model_errors >= 3 * concurrency and not settings_allow_continue and not przerwano:
                        przerwano = True
                        partial_abort = (f"Przerwano po {model_errors} błędach modelu "
                                         f"(tryb równoległy, concurrency={concurrency})")
                        for f in przyszle:
                            f.cancel()
            # Rekordy zostały już dopisane do `records` na bieżąco, pod `_zapis_lock`.
            # Pętla „uzupełniająca”, która tu wcześniej stała, była MARTWA: czytała
            # `wyniki[i]`, którego nikt nigdy nie wypełniał. Po `cancel()` anulowane
            # zadania po prostu nie mają rekordu — i tak ma być, bo nie wysłano ich
            # do modelu. Ich liczbę podajemy w `summary["aborted_tasks"]`.
            records.sort(key=lambda r: r.get("_pozycja", 10**9))

    except KeyboardInterrupt:
        # ── #86: przerwany przebieg MUSI zostawić jawne stany ──
        # Bez tego checkpoint znał tylko zadania ZAKOŃCZONE: `running`
        # (zadanie w locie, które przerwał Ctrl+C) wyglądało identycznie jak
        # `pending` (nigdy nie wysłane), a planowanych kluczy nie było wcale.
        # Zapisujemy TYLKO przy przerwaniu — normalny przebieg nie dostaje
        # drugiego zapisu po każdym zadaniu (byłoby ~3,5 GB I/O przy 1786).
        if checkpoint_path:
            _zapisz_checkpoint(checkpoint_path, records, total, _nazwa_modelu,
                               model_errors, infra_skips,
                               partial_abort or "przerwane (KeyboardInterrupt)",
                               spec=spec, states=states, runspec_path=runspec_path)
        raise
    # `_pozycja` to szczegół implementacyjny sortowania — nie może wyciec do
    # JSON-a ani do Markdowna, bo testy porównują rekordy słownik w słownik,
    # a archiwalne przebiegi tego pola nie mają.
    for rec in records:
        rec.pop("_pozycja", None)

    if progress:
        _progress_line(total + 1, total, None, records, t_start, csum_sq)
        _print_run_summary(records, time.perf_counter() - t_start)
    summary = summarize(records, model_errors=model_errors, partial_abort=partial_abort,
                        infra_skips=infra_skips, aborted=len(przerwane_zadania),
                        planned=total)
    summary.pop("tasks", None)
    # Versioned result schema: plik wynikowy SAM mówi, z jakiego RunSpecu
    # pochodzi, jaki był kompletny plan i w jakim stanie jest każde zadanie.
    summary.update({
        "schema_version": SCHEMA_VERSION,
        "states_schema": list(STANY),
        "run_spec_id": spec.spec_id,
        "run_spec_ref": spec.ref(runspec_path),
        "runspec_path": runspec_path,
        "planned_keys": list(spec.planned_keys),
        "states": states,
    })
    if concurrency > 1:
        summary["concurrency"] = concurrency
        if przerwane_zadania:
            # Bez tego raport wygląda, jakby model poległ na wszystkich zadaniach —
            # a część po prostu nie została wysłana (przerwanie po błędach).
            summary["aborted_tasks"] = len(przerwane_zadania)
            summary["aborted_keys"] = przerwane_zadania[:50]
        summary["concurrency_note"] = (
            f"Przebieg równoległy ({concurrency} zapytania naraz): tok/s i TTFT są "
            f"zaniżone względem pojedynczego zapytania — to miara przepustowości.")
    return {**summary, "tasks": records}


def _count_infra(records: list[dict], kind: str) -> int:
    """Ile rekordów to błąd modelu (`llm`) albo pominięcie (`toolchain`).

    Działa też na plikach sprzed rozdziału liczników: stary przebieg nie miał pola
    `_infra`, ale zostawił ślad w `detail` — „POMINIĘTO: INFRASTRUKTURA: brak
    kompilatora…” to pominięcie, a „BLAD: …” to błąd modelu. Rozpoznajemy po treści,
    więc archiwalne wyniki też da się rozliczyć uczciwie.
    """
    def _jest_pominieciem(r: dict) -> bool:
        detail = str(r.get("detail", ""))
        return detail.startswith("POMINIĘTO") or "INFRASTRUKTURA" in detail[:80]

    if kind == "toolchain":
        return sum(1 for r in records if r.get("error") and _jest_pominieciem(r))
    return sum(1 for r in records if r.get("error") and not _jest_pominieciem(r))


def _skip_reasons(records: list[dict]) -> dict[str, int]:
    """Pominięcia w rozbiciu na dziedziny — „brak czego” ma być widać od razu."""
    powody: dict[str, int] = {}
    for r in records:
        if r.get("error") and (str(r.get("detail", "")).startswith("POMINIĘTO")
                               or "INFRASTRUKTURA" in str(r.get("detail", ""))[:80]):
            domena = str(r.get("domain") or "?")
            powody[domena] = powody.get(domena, 0) + 1
    return dict(sorted(powody.items(), key=lambda kv: -kv[1]))


def summarize(records: list[dict], model_errors: int | None = None,
              partial_abort: str = "", infra_skips: int | None = None,
              aborted: int = 0, planned: int | None = None) -> dict:
    """Liczy podsumowanie jakości z listy rekordów zadań.

    Wydzielone z `run_quality`, żeby `localbench resume` liczył wynik **dokładnie tą samą
    logiką** (bez kopiowania wzorów). Rekordy z `error=True` nie wchodzą do mianownika.
    """
    by_domain: dict[str, dict] = {}
    by_difficulty: dict[str, dict] = {}
    by_level: dict[str, dict] = {}
    for rec in records:
        if rec.get("error"):
            continue
        # `summarize()` czyta PLIKI wyników, także te sprzed lat i te pisane ręcznie.
        # `rec["domain"]`/`rec["difficulty"]` rzucały `KeyError` i wywalały CAŁE
        # podsumowanie modelu — jedna niekompletna próbka kładła raport.
        dom = by_domain.setdefault(rec.get("domain") or "?",
                                   {"score": 0.0, "max": 0.0, "count": 0, "static_count": 0})
        dom["score"] += effective_score(rec.get("score"), rec.get("level"))
        dom["max"] += weight_factor(rec.get("level")); dom["count"] += 1
        if rec.get("static_eval"):
            dom["static_count"] += 1
        dif = by_difficulty.setdefault(f"d{rec.get('difficulty') or 0}", {"score": 0.0, "max": 0.0, "count": 0})
        dif["score"] += effective_score(rec.get("score"), rec.get("level"))
        dif["max"] += weight_factor(rec.get("level")); dif["count"] += 1
        # skala B/E/M/H/V/U — po niej raportuje się trudność
        lvl = by_level.setdefault(str(rec.get("level") or 0),
                                  {"score": 0.0, "max": 0.0, "count": 0})
        lvl["score"] += effective_score(rec.get("score"), rec.get("level"))
        lvl["max"] += weight_factor(rec.get("level")); lvl["count"] += 1
    for group in (by_domain, by_difficulty, by_level):
        for value in group.values():
            value["pct"] = round(100.0 * value["score"] / value["max"], 2) if value["max"] else 0.0
    poziomy = {1: "łatwe", 2: "średnie", 3: "trudne", 4: "bardzo trudne", 5: "ekstremalne"}
    for key, value in by_difficulty.items():
        try:
            value["label"] = poziomy.get(int(key.lstrip("d")), key)
        except ValueError:
            value["label"] = key
    for value in by_domain.values():
        sc = value.get("static_count", 0)
        value["static"] = sc == value["count"] > 0        # cała domena statyczna
        value["mixed"] = 0 < sc < value["count"]          # część wykonana, część opisowa
    # skala B/E/M/H/V/U: litera + nazwa + kolejność (raport sortuje po numerze)
    from .tasks import LEVELS

    for key, value in by_level.items():
        try:
            num = int(key)
        except ValueError:
            num = 0
        letter, name = LEVELS.get(num, ("?", "?"))
        value["num"] = num
        value["letter"] = letter
        value["label"] = name

    def _group_pct(domains_set: list[str]) -> tuple[float | None, int]:
        # `.get()` — jak w reszcie `summarize()`: pliki wyników bywają niekompletne,
        # a `KeyError` na jednej próbce kładł CAŁE podsumowanie modelu.
        sub = [r for r in records if r.get("domain") in domains_set and not r.get("error")]
        if not sub:
            return None, 0   # brak zadań w tej grupie ≠ 0% (nie zaniżamy wyniku)
        pkt = sum(effective_score(r.get("score"), r.get("level")) for r in sub)
        moz = sum(weight_factor(r.get("level")) for r in sub)
        return round(100.0 * pkt / moz if moz else 0.0, 1), len(sub)

    coding_pct, coding_n = _group_pct(CODING_DOMAINS)
    lang_pct, lang_n = _group_pct(LANGUAGE_DOMAINS)

    # błędy infrastruktury (timeout serwera, utrata połączenia) nie są odpowiedziami modelu:
    # liczymy je osobno i wyłączamy z mianownika, żeby nie zaniżały jakości
    answered = [r for r in records if not r.get("error")]
    total = sum(effective_score(r.get("score"), r.get("level")) for r in answered)
    max_w = sum(weight_factor(r.get("level")) for r in answered)
    total_flat = sum(effective_score(r.get("score")) for r in answered)
    # Ile zadań model MIAŁ odpowiedzieć: ocenione + błędy modelu + anulowane
    # + pominięcia toolchainowe. To pokrycie, nie liczba rekordów — po `cancel()`
    # anulowane nie mają rekordu, więc `len(records)` byłoby mylące.
    _zapisane = (len(answered)
                 + (_count_infra(records, "llm") if model_errors is None else model_errors)
                 + aborted
                 + (_count_infra(records, "toolchain") if infra_skips is None else infra_skips))
    # ── WADA #72: mianownikiem pokrycia jest liczba WYBRANYCH ZADAŃ ──
    # Zmierzone (ocena zewnętrzna): wybrano 100 zadań, model odpowiedział na 30,
    # potem padły 3 odpowiedzi i pętla się przerwała. Raport pokazał
    # `expected_tasks = 33` i `coverage_pct = 90,91%` — czyli 67 zadań, których
    # NIGDY NIE WYSŁANO, po prostu zniknęło z rachunku. Bramka pokrycia w
    # `report.py` ma próg 90%, więc taki przebieg przechodził jako pełnowartościowy.
    #
    # Poprawne mianownik to `planned` (ile zadań wybrano do przebiegu), gdy jest
    # znane. `_zapisane` zostaje jako pole diagnostyczne („ile wiemy”).
    _expected = planned if (planned and planned > _zapisane) else _zapisane
    # ── JEDNA definicja wyniku ───────────────────────────────────────────────
    # Wcześniej `score`/`max` były sumami BEZ wag, a `pct` liczyło się Z wagami:
    # w przebiegu 20261111 raport pokazywał jednocześnie 326/1076 (30,3% z dzielenia)
    # i 27,9% (`pct`). Dwie liczby w jednym wierszu, różniące się o 2,4 pkt proc.,
    # to zaproszenie do pomyłki przy porównywaniu modeli i przy publikacji.
    # Teraz `score`/`max` to sumy WAŻONE (te same, z których powstaje `pct`),
    # a wynik nieważony zostaje wyłącznie jako pole porównawcze z archiwum.
    return {
        "ok": True,
        "score": round(total, 3),
        "max": round(max_w, 3),
        "pct": round(100.0 * total / max_w, 2) if max_w else 0.0,
        # wynik nieważony zostaje dla porównań z archiwalnymi przebiegami
        # 2 miejsca, nie 1: użytkownik zażądał dwóch miejsc po przecinku WSZĘDZIE,
        # gdzie pojawia się wynik. To pole trafia do JSON-a i było jedynym miejscem
        # w całym raporcie z jednym miejscem (66.7 vs 66.67 obok siebie w tym samym
        # pliku — mylące przy porównywaniu z archiwum).
        "pct_unweighted": round(100.0 * total_flat / len(answered), 2) if answered else 0.0,
        "score_unweighted": round(total_flat, 3),
        "max_unweighted": float(len(answered)),
        # `model_errors` = wyłącznie błędy modelu/serwera. POMINIĘCIA (brak toolchainu)
        # liczymy osobno: w plikach sprzed rozdziału obu liczników `model_errors`
        # zawiera jedno i drugie, więc dla starych przebiegów wyprowadzamy podział
        # z treści rekordu — bez tego raport dalej twierdziłby „błąd serwera/timeout”.
        "model_errors": _count_infra(records, "llm") if model_errors is None else model_errors,
        "infra_skips": _count_infra(records, "toolchain") if infra_skips is None else infra_skips,
        # skąd dokładnie te pominięcia — po domenie, żeby od razu było widać,
        # którego kompilatora brakuje („c: 10, cpp: 8, postgres: 3”)
        "infra_reasons": _skip_reasons(records),
        "partial_abort": partial_abort,
        "answered_tasks": len(answered),
        "total_tasks": len(records),
        # POKRYCIE: ile zadań, które model MIAŁ odpowiedzieć, faktycznie ma ocenę.
        # Mianownik `max` liczy się tylko z zadań ocenionych — bez tego pola model,
        # któremu przebieg przerwał się po 4 zadaniach (wszystkie trafione), miałby
        # 100% i wygrałby ranking z modelem ocenionym na 1452 zadaniach. Zmierzone:
        # 4/4 trafione = 100,0% vs 6/10 trafionych = 60,0%.
        "coverage_pct": round(100.0 * len(answered) / _expected, 2) if _expected else 0.0,
        "expected_tasks": _expected,
        # ile zadań w ogóle NIE ZOSTAŁO WYSŁANYCH (przerwanie, błąd) — tego brakowało:
        "not_sent_tasks": max(0, _expected - _zapisane),
        "planned_tasks": planned,
        "by_domain": by_domain,
        "by_category": by_domain,           # zgodnosc ze starym raportem
        "by_difficulty": by_difficulty,
        # izolacja kontekstu: ile zadań faktycznie startowało z czystego stanu
        "context_cleared_tasks": sum(1 for r in answered if r.get("context_cleared")),
        "context_isolation_ok": bool(answered) and all(r.get("context_cleared") for r in answered),
        "context_reset_note": next((r.get("context_reset_unsupported") for r in answered
                                    if r.get("context_reset_unsupported")), None),
        "coding_pct": coding_pct,
        "coding_tasks": coding_n,
        "language_pct": lang_pct,
        "language_tasks": lang_n,
        "tasks": records,
        "by_level": by_level,
        "avg_decode_tps": _avg([r.get("decode_tps") for r in answered]),
        "avg_ttft_s": _avg([r.get("ttft_s") for r in answered]),
        "total_wall_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
        # sumy tokenów: „ile model przeczytał i napisał”, potrzebne do oceny kosztu
        "tokens_in_total": sum(int(r.get("tokens_in") or 0) for r in records),
        "tokens_out_total": sum(int(r.get("tokens_out") or 0) for r in records),
        "tasks_with_in_tokens": sum(1 for r in records if r.get("tokens_in") is not None),
        # zaliczone / częściowe / oblane — po ludzku, nie tylko średnia
        # kubełki PO PROGU (PASS_THRESHOLD): ± = >= 67% i < 100%
        "passed": sum(1 for r in answered if _score_of(r) >= 0.999),
        "partial": sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "failed": len(answered) - sum(1 for r in answered if _score_of(r) >= 0.999)
                  - sum(1 for r in answered if PASS_THRESHOLD <= _score_of(r) < 0.999),
        "duration_s": round(sum(r.get("wall_s") or 0 for r in records), 1),
    }


def _avg(values: list) -> float | None:
    vals = [v for v in values if v]
    return round(sum(vals) / len(vals), 2) if vals else None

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
import time

from .client import LLMClient, LLMError, context_reset_confirmed
from .config import ModelConfig, Settings
from .infra import GradingInfrastructure, is_infra_error
from .plan import EtaModel, interleave, task_cost
from .tasks import (CODING_DOMAINS, LANGUAGE_DOMAINS, Task, build_user_prompt,
                     get_task, get_tasks)
from .util import extract_code, median, truncate
from ._sql_extract import extract_sql


# --------------------------------------------------------------------- kod
# Re-eksport dla istniejących wywołań i diagnostyki.
from .quality_deps import _ZALEZNOSCI_SRODOWISKA, _brak_zaleznosci


def _run_python(code: str, extra: str | None, data_files: dict[str, str] | None = None,
                timeout_s: int = 60) -> dict:
    """Kod Pythona uruchamiany wyłącznie przez piaskownicę (patrz localbench/sandbox.py)."""
    from .sandbox import run_python_sandboxed

    result = run_python_sandboxed(code, extra, data_files, timeout_s=timeout_s)
    result["output"] = truncate(result.get("output", ""), 900)
    return result


# SQL w izolowanym workerze — moduł własny (#88); re-eksport dla API.
from .sql_run import _run_sql, _run_sql_impl, _sql_has_forbidden_window


def _run_cs(code: str, timeout_s: int = 120) -> dict:
    """Realna kompilacja C# przez `dotnet` (tylko jesli dostepne)."""
    from .sandbox import require_host_isolation as _wymagaj
    _odmowa = _wymagaj()
    if _odmowa:
        return {"passed": False, "output": _odmowa["output"],
                "blocked": True, "isolated": False, "safe": False}
    dotnet = shutil.which("dotnet")
    if not dotnet:
        return {"passed": False, "blocked": True,
                "output": "brak `dotnet` w PATH — pomiń lub użyj oceny statycznej"}
    with tempfile.TemporaryDirectory(prefix="localbench-cs-") as tmp:
        with open(os.path.join(tmp, "answer.cs"), "w", encoding="utf-8") as fh:
            fh.write(code)
        from .sandbox import _clean_env, _stamp_policy, worker_run
        from .isolated_worker import WorkerUnavailable
        try:
            proc = worker_run([dotnet, "build", "--nologo", "-v", "q"], cwd=tmp,
                              timeout=timeout_s, env=_clean_env(),
                              readonly=(os.path.dirname(os.path.realpath(dotnet)),))
        except subprocess.TimeoutExpired:
            return _stamp_policy({"passed": False, "output": f"TIMEOUT kompilacji {timeout_s}s", "safe": True})
        except (WorkerUnavailable, OSError) as exc:
            return {"passed": False, "blocked": True, "isolated": False, "safe": False,
                    "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}"}
        out = ((proc.stdout or "") + (proc.stderr or "")).strip()
        return _stamp_policy({"passed": proc.returncode == 0, "output": truncate(out, 900), "safe": True})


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


def _checked_python(code: str, tests: str | None, data_files: dict[str, str] | None) -> dict:
    result = _run_python(code, tests, data_files)
    if result.get("blocked"):
        raise GradingInfrastructure(result.get("output", "worker nie wystartował"))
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
    return result


def _ocen_blok_python(task: Task, code: str) -> tuple[float, str]:
    """Ocenia JEDEN blok kodu Pythona. Wydzielone z `_evaluate`, bo odpowiedź
    może mieć kilka bloków i każdy trzeba spróbować osobno."""
    if not code.strip():
        return 0.0, "pusty blok kodu"
    from .static_eval import python_forbidden_construct
    problem = python_forbidden_construct(code, task.python_forbid_names, task.python_forbid_reverse_slice, task.python_require_decimal)
    if problem:
        return 0.0, problem
    if task.key == "ds-topk-kod":
        from ._python_method_review import heapq_call_in_top_k
        if not heapq_call_in_top_k(code):
            return 0.0, "wymagane jawne użycie heapq w funkcji top_k (kontrola statyczna)"
    if task.key == "u-top-python-suma-cyfr":
        # Kontrola jednego jawnego wyniku, nie dowód wykonania obliczenia.
        import ast
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return 0.0, "niepoprawna składnia Pythona"
        if any(isinstance(n, ast.Constant) and
               (n.value == 1366 or isinstance(n.value, str) and "1366" in n.value)
               for n in ast.walk(tree)):
            return 0.0, "wynik 1366 zapisany na sztywno"
        # Wynik ukryty w wyrażeniu (1365 + 1, int("13" + "66")) omija kontrolę literału.
        # Ten sam program z innym wykładnikiem musi wypisać sumę cyfr nowej potęgi.
        exponents = [n for n in ast.walk(tree) if isinstance(n, ast.Constant)
                     and type(n.value) is int and n.value == 1000]
        if not exponents:
            return 0.0, "brak wykładnika 1000 w kodzie: wynik nie jest liczony z 2^1000"
        from .native import check_stdout
        for exponent in (100, 500):
            for node in exponents:
                node.value = exponent
            probe = _checked_python(ast.unparse(tree), None, task.data_files)
            digit_sum = str(sum(map(int, str(2 ** exponent))))
            ok, detail = check_stdout(probe, [digit_sum], wymagaj_passed=False)
            if not ok:
                return 0.0, f"po zamianie wykładnika 1000 na {exponent} oczekiwano {digit_sum}: {detail}"
    result = _checked_python(code, task.test_code, task.data_files)
    if result.get("escape_reason"):
        return 0.0, result["output"][:600]
    # OD #85: `passed` pochodzi z_gradera w procesie RODZICA, nie z wyjścia
    # kandydata. Dziecko zwraca wyłącznie DANE; asercje (i ich licznik) biegną
    # poza jego procesem. Stary komentarz o „PASS w wyjściu" opisywał #69.
    tests_ok = not task.test_code or result["passed"]
    josephus = task.key == "v-top-jozefat-python"
    split_score = bool((task.python_score_stdout_separately or josephus) and task.test_code and task.expected_stdout)
    if not tests_ok and not split_score:
        detail = result["output"][:600]
        if task.python_partial_test is not None:
            score, tests = task.python_partial_test
            partial = _checked_python(code, tests, task.data_files)
            if partial["passed"]:
                return score, f"zaliczono test częściowy; pełny test: {detail}"
        return 0.0, detail
    if not task.test_code and ("blad uruchomienia" in result["output"] or "TIMEOUT" in result["output"]):
        return 0.0, result["output"][:600]
    if task.expected_stdout:
        from .native import check_stdout

        # RPC zwraca raport asercji, nie stdout uruchomionego modułu.
        # Odrębny przebieg sprawdza wyjście, bez traktowania jego treści jako PASS.
        stdout_result = _run_python(code, None, task.data_files) if task.test_code else result
        if stdout_result.get("blocked"):
            raise GradingInfrastructure(stdout_result.get("output", "worker nie wystartował"))
        if stdout_result.get("escape_reason"):
            return 0.0, stdout_result["output"][:600]
        brak_stdout = _brak_zaleznosci(stdout_result.get("output", ""))
        if brak_stdout:
            raise LLMError(f"INFRASTRUKTURA: brak pakietu '{brak_stdout}' w środowisku")
        ok, detail = check_stdout(stdout_result, task.expected_stdout,
                                  wymagaj_passed=False, unordered=task.stdout_unordered,
                                  exact_lines=split_score)
        if josephus:
            from ._python_method_review import JOSEPHUS_DEMO_VALUES, JOSEPHUS_SCALE_PROBE, josephus_source_probes
            iterative, demo_code = josephus_source_probes(code)
            method_ok = tests_ok and iterative and _checked_python(code, JOSEPHUS_SCALE_PROBE, task.data_files)["passed"]
            demo_ok = False
            if ok and demo_code is not None:
                demonstration = _checked_python(demo_code, None, task.data_files)
                demo_ok, _ = check_stdout(demonstration, [str(value) for value in JOSEPHUS_DEMO_VALUES],
                                          wymagaj_passed=False, exact_lines=True)
            return (int(tests_ok) + int(method_ok) + int(demo_ok)) / 3, (
                f"funkcja: {result['output'][:220]}; metoda iteracyjna: {method_ok}; "
                f"wyjście wywołań: {demo_ok}; {detail}"
            )
        if split_score:
            return (int(tests_ok) + int(ok)) / 2, f"funkcja: {result['output'][:300]}; wyjście: {detail}"
        return (1.0 if ok else 0.0), detail
    return 1.0, result["output"][:600]


def _single_code_fence(text: str, language: str) -> str | None:
    lines = (text or '').replace('\r\n', '\n').replace('\r', '\n').split('\n')
    first = next((i for i, line in enumerate(lines) if line.strip(' \t')), len(lines))
    last = next((i for i in reversed(range(len(lines))) if lines[i].strip(' \t')), -1)
    if last - first < 2:
        return None
    opening = re.fullmatch(rf'( {{0,3}})(`{{3,}})[ \t]*{re.escape(language)}[ \t]*', lines[first], re.I)
    if not opening:
        return None
    padding, fence = opening.groups()
    closing = re.compile(rf' {{0,3}}`{{{len(fence)},}}[ \t]*')
    body = lines[first + 1:last]
    if not closing.fullmatch(lines[last]) or any(map(closing.fullmatch, body)):
        return None
    # Markdown removes up to the opening indentation from each content line.
    return '\n'.join(line[min(len(padding), len(line) - len(line.lstrip(' '))):] for line in body)


def _evaluate(task: Task, text: str, cs_compile: bool = False) -> tuple[float, str]:
    """JEDYNY punkt dyspozycji oceny — tutaj tez obowiazuje polityka #90.

    Niskopoziome bramy w sandbox/rpc_grader/native/mini_swe sa obrona w
    glebi; ta brama decyduje o calej WARSTWIE jakosci, zeby zadanie bez
    izolacji wypadlo z mianownika (`INFRASTRUKTURA`) zamiast dostac zero
    za „zla odpowiedz”.
    """
    from .native_ext import ToolchainMissing as _ToolchainMissing
    from .sandbox import require_host_isolation as _wymagaj

    _odmowa = _wymagaj()
    # `cs` bez --cs-compile to ocena STATYCZNA (zaden proces nie startuje).
    from .v3.execution import requires_execution
    if _odmowa and requires_execution(task, cs_compile=cs_compile):
        raise LLMError("INFRASTRUKTURA: " + _odmowa["output"])

    if task.kind == "code":
        if task.python_require_single_block:
            code = _single_code_fence(text, 'python')
            if code is not None:
                return _ocen_blok_python(task, code)
            return 0.0, "wymagany jeden kompletny blok python bez dodatkowego tekstu"
        # JEŚLI ZADANIE NIE WYMAGA JEDNEGO BLOKU: odpowiedź „najpierw złe podejście,
        # potem poprawne" albo „rozwiązanie + przykład użycia" ma kilka bloków;
        # `extract_code` bierze pierwszy, więc poprawny kod w drugim bloku dawał
        # 0,00. Próbujemy KAŻDEGO bloku i bierzemy najlepszy wynik.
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
            if numer == 1 or ocena[0] > najlepszy[0]:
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
        if task.sql_require_single_block:
            query = _single_code_fence(text, 'sql')
            if query is None:
                return 0.0, "wymagany jeden kompletny blok sql bez dodatkowego tekstu"
        else:
            query = extract_sql(text)
        if not query.strip():
            # Jednolity, konkretny powód. Wcześniej `sql` i `postgres` dawały
            # różne komunikaty („brak zapytania SQL” vs to samo z innej ścieżki),
            # a przy `c`/`cpp` było widać, że model nie dał bloku kodu.
            return 0.0, ("brak bloku SQL w odpowiedzi — model nie oddał zapytania "
                         "w ogrodzeniu ```sql``` ani gołym SELECT")
        if task.kind == "sql":
            if task.sql_forbid_windows and _sql_has_forbidden_window(query):
                return 0.0, "zadanie zabrania funkcji okienkowych i PERCENTILE_*"
            result = _run_sql(query, task.sql_setup or "", task.sql_expected or [],
                              ordered=task.sql_ordered, required_columns=task.sql_required_columns)
            if result.get("blocked"):
                raise LLMError("INFRASTRUKTURA: " + result["output"])
            if result["passed"] and task.key == "u-top-sql-mediana":
                # Dodatkowe zbiory: parzysta liczba elementów i duplikaty.
                # Każde zapytanie wykonuje się w oddzielnym izolowanym workerze.
                fixtures = (
                    ("CREATE TABLE pomiar(id INT, wartosc INT);"
                     "INSERT INTO pomiar VALUES (1,1),(2,2),(3,3),(4,4);", [(2.5,)]),
                    ("CREATE TABLE pomiar(id INT, wartosc INT);"
                     "INSERT INTO pomiar VALUES (1,-5),(2,-5),(3,10),(4,90),(5,90);", [(10.0,)]),
                )
                for setup, expected in fixtures:
                    extra = _run_sql(query, setup, expected)
                    if extra.get("blocked"):
                        raise LLMError("INFRASTRUKTURA: " + extra["output"])
                    if not extra["passed"]:
                        return 0.0, "dodatkowy przypadek mediany: " + extra["output"][:500]
            if not result["passed"]:
                return 0.0, result["output"][:600]
            for index, (setup, expected) in enumerate(task.sql_fixtures, start=1):
                extra = _run_sql(query, setup, expected, ordered=task.sql_ordered,
                                 required_columns=task.sql_required_columns)
                if extra.get("blocked"):
                    raise LLMError("INFRASTRUKTURA: " + extra["output"])
                if not extra["passed"]:
                    return 0.0, f"dodatkowy przypadek SQLite {index}: " + extra["output"][:500]
            return 1.0, result["output"][:600]

        from .native_ext import ToolchainMissing as ExtMissing, run_postgres

        try:
            result = run_postgres(query, task.sql_setup or "", task.sql_expected or [],
                                  required_columns=task.sql_required_columns,
                                  required_types=task.pg_required_types,
                                  require_series=task.pg_require_series)
        except ExtMissing as exc:
            raise GradingInfrastructure(str(exc)) from exc
        return (1.0 if result["passed"] else 0.0), result["output"][:600]

    if task.kind == "kotlin":
        from .native_ext import ToolchainMissing as ExtMissing, evaluate_kotlin
        code = extract_code(text, ("kotlin", "kt"))
        if not code.strip():
            return 0.0, "brak bloku kodu kotlin w odpowiedzi"
        banned = [w for w in (task.forbid_in_code or []) if w in code]
        if banned:
            return 0.0, f"użyto zakazanej konstrukcji: {', '.join(banned)}"
        try:
            return evaluate_kotlin(task, code)
        except ExtMissing as exc:
            raise GradingInfrastructure(str(exc)) from exc

    if task.kind == "cs":
        static_score, static_detail = (task.evaluator(text, "") if task.evaluator else (0.0, "brak evaluatora"))
        if cs_compile:
            code = extract_code(text) or text
            if task.key == "cs-linq":
                from .csharp_linq import run_linq_cases
                result = run_linq_cases(code)
            else:
                result = _run_cs(code)
            if result.get("blocked"):
                raise LLMError("INFRASTRUKTURA: " + result["output"])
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
        # F0421: wymagana konstrukcja (CO NAJMNIEJ jedna z listy) — sprawdzana
        # na istotnym kodzie (bez komentarzy/napisów/białych znaków), więc sam
        # poprawny stdout bez wymaganej formy już nie wystarcza.
        if task.require_in_code:
            from .static_eval import c_significant_code
            znaczacy = c_significant_code(code)
            if not any(w.replace(" ", "") in znaczacy for w in task.require_in_code):
                return 0.0, f"brak wymaganej konstrukcji: {' / '.join(task.require_in_code)}"
        # F0527: koniunkcja konstruktów — każdy z listy musi wystąpić.
        if task.require_all_in_code:
            from .static_eval import c_significant_code
            znaczacy = c_significant_code(code)
            brak = [w for w in task.require_all_in_code if w.replace(" ", "") not in znaczacy]
            if brak:
                return 0.0, f"brak wymaganych konstrukcji: {', '.join(brak)}"
        try:
            result = run_native(task.kind, code, timeout_s=20)
        except ToolchainMissing as exc:
            raise GradingInfrastructure(str(exc)) from exc
        ok, detail = check_stdout(result, task.expected_stdout or [], unordered=task.stdout_unordered)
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
        # Ewaluatory tekstowe moga byc WYKONAWCZE (git/bash/js uruchamiaja
        # podprocesy, mimo ze `kind == "text"`). Oznaczamy je wprost przy
        # rejestracji; brama nie moze zalezec od zgadywania po nazwie modulu.
        if _odmowa and getattr(task.evaluator, "requires_exec", False):
            raise LLMError("INFRASTRUKTURA: " + _odmowa["output"])
        try:
            score, detail = task.evaluator(text, "")
        except (_ToolchainMissing, OSError, ImportError) as exc:
            # brak narzędzia (node/git/kotlinc) to wina ŚRODOWISKA, nie modelu —
            # zadanie ma trafić do „pominiętych”, a nie do porażek z zerem.
            raise GradingInfrastructure(str(exc)) from exc
        except GradingInfrastructure:
            raise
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
            raise LLMError(f"błąd ewaluatora: {type(exc).__name__}: {exc}") from exc

        if str(detail).startswith("POMINIĘTO: INFRASTRUKTURA"):
            raise GradingInfrastructure(str(detail))
        return score, detail
    return 0.0, "brak evaluatora"



# ── #88 (P2): SCORING + PRESENTATION wydzielone, API bez zmian ───────────
# `quality.py` zostaje orchestratorem: grading dispatch, harmonogram i pętla.
# To są ALIASY (ten sam obiekt), nie kopie — `cli.py`, `tasks_version.py`,
# `tools/` i testy importujące `from localbench.quality import summarize`
# dostają dokładnie tę samą funkcję. `run_quality()` woła nazwy z własnego
# globals, więc monkeypatch na `quality._progress_line` / `_use_color` działa.
from .scoring import (                                    # noqa: E402,F401
    PASS_THRESHOLD, LEVEL_WEIGHT, level_weight, weight_factor,
    _level_of, _score_of, effective_score, score_pct, weighted_pct,
    _count_infra, _skip_reasons, _avg, summarize,
    self_grade_value, self_grade_weighted_pct,
)
from .progress import (                                   # noqa: E402,F401
    MARK_PASS, MARK_PART, MARK_FAIL, MARK_ERR, MARK_SKIP,
    COLOR, RESET, LEVEL_COLOR, LEVEL_COLOR_FALLBACK,
    _ansi_re, _fmt_eta, _fmt_dur, _supports_256, _ansi_pad, _use_color,
    _level_paint, _mark, _szerokosc_numeru, PROGRESS_COLUMNS,
    PROGRESS_HEADER, _progress_render, _progress_header, _progress_line,
    _print_run_summary,
)


def _run_one_task(client: LLMClient, model, settings, task, *,
                  cs_compile: bool, max_tokens_cap: int, concurrency: int = 1) -> dict:
    """Wykonuje JEDNO zadanie i zwraca rekord. Bez drukowania, bez stanu wspólnego.

    Wydzielone z `run_quality`, żeby tryb równoległy mógł wołać to samo w wątkach.
    Funkcja jest czysta: nie dotyka `records`, nie liczy średnich, nic nie drukuje —
    wszystkie decyzje (próg błędów, kolejność, ekran) podejmuje wołający.
    """
    from .runspec import effective_answer_tokens
    max_tokens = effective_answer_tokens(task, settings, max_tokens_cap)
    concurrency = max(1, int(concurrency or getattr(settings, "concurrency", 1) or 1))

    # Każde zadanie wysyła nową rozmowę (system+user, bez historii). Reset
    # jest próbą, a izolacja/cache zależą od endpointu i zachowania serwera.
    #
    # UWAGA NA `--jobs > 1`: `reset_context()` czyści stan GLOBALNY serwera
    # (slot + KV cache). Wywołane w wątku B, gdy wątek A właśnie generuje,
    # może kasować kontekst A w połowie; w niektórych implementacjach może
    # też zwiększyć koszt ponownego przetwarzania promptu.
    # Zmierzone: 6 zadań startujących co 0,15 s → 5 z 6 resetów trafiło
    # w cudze generowanie.
    # W trybie równoległym NIE czyścimy globalnych slotów. Nowa rozmowa nie
    # dowodzi erase KV. Parametr cache_prompt nie zawsze jest wysyłany (np.
    # natywne v0) ani nie dowodzi erase KV, nawet jeśli został wysłany.
    cleared = False
    reset_unsupported = ""
    if getattr(settings, "reset_context_per_task", True):
        if concurrency > 1:
            reset_unsupported = (
                "tryb równoległy (--jobs > 1): czyszczenie slotów/KV cache pominięte — "
                "kasowałoby kontekst zadania generowanego równolegle; nowa rozmowa "
                "nie potwierdza izolacji, cache zależy od endpointu i serwera"
            )
        else:
            try:
                info = client.reset_context()
                cleared = context_reset_confirmed(info)
                reset_unsupported = str(info.get("unsupported") or
                                        ("brak potwierdzenia erase wszystkich slotow" if not cleared else ""))
            except Exception as exc:
                cleared = False
                reset_unsupported = f"błąd: {exc}"[:200]

    from .sandbox import exec_policy
    # B7/A12: deklaratywny kontrakt i uruchomienie warstwy v3 sa w jednym
    # module polityki. Tutaj zostaje tylko liczenie jakosci i metryk transportu.
    from .v3.layer import V3RunPolicy
    policy = exec_policy()
    _v3_policy = V3RunPolicy(concurrency=concurrency)
    wspolne = {
        "key": task.key, "domain": task.domain, "title": task.title,
        "level": task.level,
        # v3: deklaratywny kontrakt (3), zanim powstaną kanał A (1) i samoocena (2).
        **_v3_policy.base_fields(task),
        "context_cleared": cleared,
        "context_reset_unsupported": reset_unsupported or None,
        "execution_mode": policy["mode"], "unsafe_exec": policy["unsafe"],
    }
    if policy["unsafe"]:
        wspolne.update(safe=False, isolated=False)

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

    # v3 (3->1->2): kanał B w resp.text; A bez wzorca; wzorzec dopiero
    # w samoocenie. Polityka izoluje bledy warstwy dodatkowej.
    _v3_pola = _v3_policy.run(client, model, settings, task, resp.text or "")

    answer_limit = int(getattr(settings, "answer_chars", 6000) or 6000)
    answer_chars = len(resp.text) if isinstance(resp.text, str) else None
    _raw_meta = getattr(resp, "raw_meta", None)
    _raw_meta = _raw_meta if isinstance(_raw_meta, dict) else {}
    _sse_error = _raw_meta.get("stream_error_event")
    metryki = {
        "channel_b_sse_error_event": _sse_error if type(_sse_error) is bool else None,
        # Pole answer nie zawsze zawiera calosc B: scoring nadal dostaje pelny tekst.
        # Metadane dotycza tworzonego rekordu, nie potwierdzaja trwalego zapisu.
        "answer": truncate(resp.text, answer_limit),
        "answer_original_chars": answer_chars,
        "answer_truncated": answer_chars > answer_limit if answer_chars is not None else None,
        "answer_truncation_limit": answer_limit,
        "tokens_out": resp.out_tokens,
        "tokens_estimated": bool((resp.usage or {}).get("estimated")),
        "tokens_in": resp.prompt_tokens,
        "decode_tps": resp.decode_tps,
        # P4: quality nie uruchamia warstwy `speed`, ale klient ZNA prefill
        # (natywne `timings` albo szacunek tokens_in/TTFT). Dotąd ginął, więc
        # raport PODSUMOWANIE miał w tej kolumnie „-” mimo realnego pomiaru.
        "prefill_tps": getattr(resp, "prefill_tps", None),
        "ttft_s": resp.ttft_s,
        "wall_s": round(resp.wall_s, 3),
        "finish_reason": resp.finish_reason,
        # limit uzyty dla TEGO zadania — bez niego raport nie wie, czy
        # `finish_reason == "length"` to sufit zadania, czy globalny limit modelu.
        # WADA #73: tu było `task.max_tokens` (deklaracja), a nie limit realnie
        # wysłany do serwera — rekord kłamał (999 vs 32).
        "max_tokens": _raw_meta.get("request_max_tokens", max_tokens),
        "max_tokens_budget": task.max_tokens,
        "max_tokens_cap": max_tokens_cap,
        **_v3_pola,
    }

    try:
        from .v3.quality_bridge import evaluate_response_b as _evaluate_b
        score, detail = (_evaluate_b if _v3_policy.enabled else _evaluate)(task, resp.text, cs_compile=cs_compile)
        score = float(score)
        if not 0 <= score <= 1:
            raise ValueError(f"score poza zakresem: {score!r}")
    except Exception as exc:
        kind = "toolchain" if is_infra_error(exc) or isinstance(exc, _INFRA_EXCEPTIONS) else "grader"
        return {**wspolne, **metryki, **_unassessed(kind, "grading", f"{type(exc).__name__}: {exc}"),
                "generation_attempted": True}

    return {**wspolne, **metryki, "score": round(score, 3), "detail": detail,
            "grade_status": "scored", "generation_attempted": True,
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


def _unassessed(kind: str, stage: str, reason: str) -> dict:
    infra = kind == "toolchain"
    return {
        "score": None, "error": True, "_infra": kind, "grade_stage": stage,
        "grade_status": "unassessed_infrastructure" if infra else "grader_error",
        "detail": ("POMINIĘTO: INFRASTRUKTURA: " if infra else "BŁĄD GRADERA: ") + reason[:900],
    }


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
        "level": task.level,
        "interface_version": getattr(task, "interface_version", "task-spec-v3"),
        "verifier_kind": getattr(task, "verifier_kind", ""),
        "capability_group": getattr(task, "capability_group", ""),
        "calibration_status": getattr(task, "calibration_status", "uncalibrated"),
        "v3_enabled": False,
        "self_grade_pct": None,
        "self_grade_weight_in_ranking": 0.0,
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
    runspec_dir: str | None = None,
) -> dict:
    """Przebieg jakości. `concurrency > 1` wysyła kilka zadań naraz.

    UWAGA na pomiar: przy `concurrency > 1` tok/s i TTFT są ZANIŻONE, bo zadania
    dzielą jeden model i CPU — to miara przepustowości, nie szybkości pojedynczego
    zapytania. Do pomiaru wydajności służy warstwa `speed` (zawsze pojedynczo).

    Przy serialnym przerwaniu po trzecim kolejnym błędzie klasyfikowanym jako
    modelu rekord wyzwalający próg nie trafia do listy ani checkpointu; zwrócony
    stan zadania i licznik błędów mogą wyprzedzać ostatni zapis checkpointu.
    """
    # ── #88: SCHEDULING wydzielony do `localbench/scheduling.py` ──
    # `concurrency` normalizujemy PRZED zbudowaniem planu, bo wchodzi do
    # `spec_id` — przebieg --jobs 3 nie jest porównywalny z --jobs 1 (#86).
    concurrency = max(1, int(concurrency or 1))
    from .scheduling import przygotuj_plan
    plan = przygotuj_plan(
        model=model, settings=settings, categories=categories, keys=keys,
        domains=domains, cs_compile=cs_compile, max_tokens_cap=max_tokens_cap,
        concurrency=concurrency, shuffle=shuffle, shuffle_seed=shuffle_seed,
        checkpoint_path=checkpoint_path, runspec_dir=runspec_dir,
    )
    tasks, eta, spec = plan.tasks, plan.eta, plan.spec
    states, runspec_path, total = plan.states, plan.runspec_path, plan.total
    from .runspec import SCHEMA_VERSION, STANY, state_for_record
    # (#10) Jeden, zamrożony obraz piaskownicy dla CAŁEJ warstwy jakości:
    # trafia do podsumowania (`quality.sandbox_status`), do każdego checkpointu
    # i przez `meta` do raportów. Sonda jest cache'owana — liczymy raz.
    from .sandbox_stamp import sandbox_stamp
    _sandbox = sandbox_stamp()
    from .grader_preflight import unavailable_tasks
    unavailable = unavailable_tasks(tasks, cs_compile=cs_compile)
    if progress and unavailable:
        print(f"  ! Próby gradera: {len(unavailable)}/{total} zadań nie będzie ocenionych.")

    # Stan WYKONANIA (nie planu) zostaje w orchestratorze — te liczniki są
    # mutowane po każdym zadaniu i nie mogą wejść do zamrożonego RunSpecu.
    records: list[dict] = []
    parallel_kinds: dict[str, str | None] = {}
    model_errors = 0          # błędy MODELU/serwera (timeout, zerwane połączenie)
    infra_skips = 0           # POMINIĘCIA: brak kompilatora/node/PGlite
    slow_streak = 0
    partial_abort = ""
    przerwane_zadania: list[str] = []   # tryb równoległy: czego NIE wysłano (cancel)
    settings_allow_continue = bool(getattr(settings, "continue_on_errors", False))

    t_start = time.perf_counter()
    csum_sq = 0.0
    # v3: samoocena ważona poziomem ma osobny licznik, nie dotyka csum_sq.
    sg_licznik = 0.0
    sg_mianownik = 0.0
    if progress and tasks:
        _progress_header()

    # Diagnostyka dotyczy tylko zwrotów funkcji zapisu, nie dowodzi trwałości
    # fizycznej ani poprawności osobnego pliku RunSpec.
    checkpoint_diag = {"wlaczony": bool(checkpoint_path), "proby": 0,
                       "nieudane": 0, "ostatni_zapis_ok": None}
    # nazwa modelu do checkpointu: `ModelConfig` ma `.served_model_name`, ale
    # checkpoint ma być czytelny także dla plików z `model.name`.
    _nazwa_modelu = str(getattr(model, "served_model_name", None)
                        or getattr(model, "name", None) or "?")

    def _ustaw_samoocene_narastajaco(rec: dict) -> None:
        nonlocal sg_licznik, sg_mianownik
        if not rec.get("error"):
            v = self_grade_value(rec)
            if v is not None:
                w = weight_factor(rec.get("level"))
                sg_licznik += (v / 100.0) * w
                sg_mianownik += w
        rec["self_grade_cumulative_pct"] = (
            round(100.0 * sg_licznik / sg_mianownik, 2) if sg_mianownik else None)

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
        _ustaw_samoocene_narastajaco(rec)
        # Wada #67: wynik był zapisywany DOPIERO po całej warstwie. Gdy jedno
        # zadanie rzuciło `PermissionError` (Windows), 22 już ocenione odpowiedzi
        # przepadały — w pliku zostawało `"quality": {}`, czyli zero rekordów.
        # Zapis przy dopisaniu rekordu; ścieżka serialnego progu błędów przerywa
        # przed tym miejscem i nie dopisuje ani nie zapisuje rekordu wyzwalającego.
        if checkpoint_path:
            ok = _zapisz_checkpoint(checkpoint_path, records, total, _nazwa_modelu, model_errors,
                                    infra_skips, partial_abort, spec=spec, states=states,
                                    runspec_path=runspec_path, sandbox_status=_sandbox) is True
            checkpoint_diag["proby"] += 1
            checkpoint_diag["nieudane"] += int(not ok)
            checkpoint_diag["ostatni_zapis_ok"] = ok
        if progress:
            _progress_line(index, total, task, records, t_start, csum_sq, last=rec,
                           eta_model=eta)

    def _wykonaj(task, **kwargs):
        if task.key in unavailable:
            kind, reason = unavailable[task.key]
            return {**_rekord_awarii(task, RuntimeError(reason)),
                    **_unassessed(kind, "preflight", reason), "generation_attempted": False}
        return _run_one_task(client, model, settings, task,
                             cs_compile=cs_compile, max_tokens_cap=max_tokens_cap, **kwargs)

    try:
        if concurrency == 1:
            for index, task in enumerate(tasks, 1):
                states[task.key] = "running"
                # Wyjątek jednego zadania nie przerywa warstwy jakości (#65).
                try:
                    rec = _wykonaj(task)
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
            from .scheduling import run_parallel

            def _odbierz(fut, index, task):
                nonlocal model_errors, infra_skips, partial_abort
                if states[task.key] != "running" and any(r["key"] == task.key for r in records):
                    return  # checkpoint may have been interrupted after the record was appended
                try:
                    rec = dict(fut.result())
                except Exception as exc:
                    rec = _rekord_awarii(task, exc)
                kind = rec.pop("_infra", None)
                if task.key not in parallel_kinds:
                    model_errors += int(kind == "llm")
                    infra_skips += int(kind == "toolchain")
                    parallel_kinds[task.key] = kind
                if kind == "llm" and model_errors >= 3 * concurrency and not (settings_allow_continue or partial_abort):
                    partial_abort = (f"Przerwano po {model_errors} błędach modelu "
                                     f"(tryb równoległy, concurrency={concurrency})")
                _zapis(index, task, rec)

            run_parallel(tasks, states, concurrency, _wykonaj, _odbierz, lambda: bool(partial_abort))
            przerwane_zadania = [task.key for task in tasks if states[task.key] == "pending"]
            records.sort(key=lambda r: r.get("_pozycja", 10**9))

    except KeyboardInterrupt:
        if concurrency > 1:
            records.sort(key=lambda r: r["_pozycja"])
            model_errors = sum(parallel_kinds.get(r["key"]) == "llm" for r in records)
            infra_skips = sum(parallel_kinds.get(r["key"]) == "toolchain" for r in records)
            for record in records:
                states[record["key"]] = state_for_record(record)
        # Preserve both submitted and never-started tasks after interruption.
        if checkpoint_path:
            _zapisz_checkpoint(checkpoint_path, records, total, _nazwa_modelu,
                               model_errors, infra_skips,
                               partial_abort or "przerwane (KeyboardInterrupt)",
                               spec=spec, states=states, runspec_path=runspec_path,
                               sandbox_status=_sandbox)
        raise
    # W trybie równoległym rekordy wpływały w kolejności ukończenia; po
    # `records.sort()` kumulatywna samoocena musi odpowiadać kolejkowaniu PLANU.
    sg_licznik, sg_mianownik = 0.0, 0.0
    for _rec in records:
        _ustaw_samoocene_narastajaco(_rec)

    # Omit the private ordering field from public records.
    for rec in records:
        rec.pop("_pozycja", None)

    if progress:
        _progress_line(total + 1, total, None, records, t_start, csum_sq)
        _print_run_summary(records, time.perf_counter() - t_start)
    summary = summarize(records, model_errors=model_errors, partial_abort=partial_abort,
                        infra_skips=infra_skips, aborted=len(przerwane_zadania),
                        planned=total)
    summary.pop("tasks", None)
    from .v3.config import v3_status
    summary["v3"] = v3_status()
    summary["checkpoint_diagnostyka"] = checkpoint_diag
    summary["self_grade_cumulative_last_pct"] = (
        records[-1].get("self_grade_cumulative_pct") if records else None)
    # Versioned result schema: plik wynikowy SAM mówi, z jakiego RunSpecu
    # pochodzi, jaki był kompletny plan i w jakim stanie jest każde zadanie.
    summary.update({
        "schema_version": SCHEMA_VERSION,
        "states_schema": list(STANY),
        "run_spec_id": spec.spec_id,
        "run_spec_ref": spec.ref(runspec_path),
        "runspec_path": runspec_path,
        "runspec_zapis_ok": getattr(plan, "runspec_zapis_ok", None),
        "execution_mode": spec.settings.get("execution_mode"),
        "unsafe_exec": spec.settings.get("execution_mode") == "unsafe",
        "planned_keys": list(spec.planned_keys),
        "states": states,
        # (#10) Pełny, zweryfikowany status piaskownicy tej warstwy — żeby
        # `resume` i raport szczegółowy znały warunki, w jakich powstały liczby.
        "sandbox_status": _sandbox,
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



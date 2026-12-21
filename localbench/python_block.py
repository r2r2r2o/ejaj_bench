"""Ocena jednego bloku kodu Pythona (wydzielona z `quality.py`, który ma zostać orkiestratorem).

`_run_python` jest pobierane z modułu `quality` w chwili wywołania, żeby podmiany
w testach (`monkeypatch.setattr(quality, "_run_python", ...)`) nadal działały.
"""
from __future__ import annotations

from .client import LLMError
from .infra import GradingInfrastructure
from .quality_deps import _brak_zaleznosci
from .tasks import Task


def _checked_python(code: str, tests: str | None, data_files: dict[str, str] | None) -> dict:
    from . import quality
    result = quality._run_python(code, tests, data_files)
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
    if task.key == "crypto-mod-inv-kod":
        from ._python_method_review import uses_builtin_modular_inverse
        if uses_builtin_modular_inverse(code):
            return 0.0, "nie używaj potęgowania modularnego z ujemnym wykładnikiem"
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
        from . import quality
        stdout_result = quality._run_python(code, None, task.data_files) if task.test_code else result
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

"""Trusted readiness checks for selected execution routes, without model inference."""
from __future__ import annotations

import ast

from .infra import is_infra_error
from .quality_deps import _ZALEZNOSCI_SRODOWISKA
from .v3.execution import requires_execution
from .v3.reference import reference_solution

# These controls use the same runner, expected process output and policy as
# submissions, but do not depend on a particular benchmark question or answer.
_NATIVE = {
    'c': '#include <stdio.h>\nint main(void) { puts("42"); return 0; }',
    'cpp': '#include <iostream>\nint main() { std::cout << 42 << "\\n"; }',
    'java': 'public class Main { public static void main(String[] args) { System.out.println(42); }}',
    'kotlin': 'fun main() { println(42) }',
}
_SHARED_ROUTES = frozenset((*_NATIVE, 'code', 'sql', 'postgres'))


def _needs_python_fixture(task) -> bool:
    """Use the real fixture when the trusted tests import a runtime dependency."""
    if task.kind != 'code' or not task.test_code:
        return False
    try:
        tree = ast.parse(task.test_code)
    except SyntaxError:
        return True  # Surface a malformed test instead of trusting a generic control.
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            if any(name.name.split('.')[0] in _ZALEZNOSCI_SRODOWISKA for name in node.names):
                return True
        if isinstance(node, ast.ImportFrom) and not node.level and node.module:
            if node.module.split('.')[0] in _ZALEZNOSCI_SRODOWISKA:
                return True
    return False


def _check_shared(kind: str) -> tuple[bool, str]:
    if kind == 'kotlin':
        from .native_ext import check_stdout, run_kotlin
        return check_stdout(run_kotlin(_NATIVE[kind]), ['42'])
    if kind in _NATIVE:
        from .native import check_stdout, run_native
        return check_stdout(run_native(kind, _NATIVE[kind]), ['42'])
    if kind == 'postgres':
        from .native_ext import run_postgres
        result = run_postgres('SELECT 42', '', [(42,)])
    elif kind == 'sql':
        from .sql_run import _run_sql
        result = _run_sql('SELECT 42', '', [(42,)])
    else:
        from .quality import _run_python
        result = _run_python('def read_value():\n    return 42', 'assert read_value() == 42')
    return result['passed'], result['output']


def unavailable_tasks(tasks, *, cs_compile: bool = False) -> dict[str, tuple[str, str]]:
    """Return key -> (failure class, reason); never substitute a model score."""
    from .quality import _evaluate
    from .sandbox import require_host_isolation

    selected = [task for task in tasks if requires_execution(task, cs_compile=cs_compile)]
    if not selected:
        return {}
    refusal = require_host_isolation()
    if refusal:
        return {task.key: ('toolchain', refusal['output']) for task in selected}
    checked: dict[str, tuple[str, str] | None] = {}
    unavailable = {}
    for task in selected:
        shared = task.kind in _SHARED_ROUTES and not _needs_python_fixture(task)
        route = f'kind:{task.kind}' if shared else f'task:{task.key}'
        if route not in checked:
            try:
                if shared:
                    ok, detail = _check_shared(task.kind)
                else:
                    # Text/evaluator routes may use different tools and hidden
                    # assertions. Exercise their own trusted positive example.
                    answer = reference_solution(task)
                    score, detail = _evaluate(task, answer, cs_compile=cs_compile) if answer else (
                        0.0, 'brak zaufanej odpowiedzi kontrolnej')
                    ok = score >= 0.999
                checked[route] = None if ok else ('toolchain' if shared else 'grader', detail)
            except Exception as exc:
                # Preserve compatibility with legacy typed-as-text infra errors.
                kind = 'toolchain' if is_infra_error(exc) or isinstance(exc, OSError) else 'grader'
                checked[route] = (kind, f'{type(exc).__name__}: {exc}')
        failure = checked[route]
        if failure is not None:
            kind, detail = failure
            unavailable[task.key] = (kind, f'próba {route}: {str(detail)[:600]}')
    return unavailable

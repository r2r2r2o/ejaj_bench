"""Wykonywanie SQL (sqlite3 w izolowanym workerze) — wydzielone z quality.py (#88).

Orchestrator, nie monolit: `quality.py` re-eksportuje stąd `_run_sql*`,
a testy importują je spod `localbench.quality` jak dotąd.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile


def _sql_has_forbidden_window(query: str) -> bool:
    """Pomija komentarze i literały; identyfikatory OVER/PERCENTILE_* są zakazane."""
    tokens = re.finditer(r"--[^\n]*|/\*[\s\S]*?\*/|'(?:''|[^'])*'|\"(?:\"\"|[^\"])*\"|`(?:``|[^`])*`|\[[^\]]*\]|[A-Za-z_][A-Za-z_0-9]*", query)
    for match in tokens:
        token = match.group()
        if token.startswith(("--", "/*", "'")):
            continue
        name = token.strip('"`[]').lower()
        if name == 'over' or name.startswith('percentile_'):
            return True
    return False


def _run_sql_impl(query: str, setup: str, expected: list[tuple], timeout_s: int = 30, *, ordered: bool = False, required_columns: dict[int, str] | None = None) -> dict:
    if not query.strip():
        return {"passed": False, "output": "brak zapytania SQL"}
    # SQLite parsuje SQL kandydata w procesie interpretera C. Nawet SELECT
    # musi mieć ten sam worker i limit czasu co pozostałe ścieżki wykonawcze.
    import json
    from .sandbox import _clean_env, _limits_kwargs, require_host_isolation, worker_run
    from .isolated_worker import WorkerUnavailable
    odmowa = require_host_isolation()
    if odmowa:
        return odmowa
    source = r"""
import json, sqlite3, sys
payload = json.loads(sys.stdin.read())
conn = sqlite3.connect(':memory:')
try:
    conn.executescript(payload['setup'])
    # Setup jest zaufany. Dopiero po nim egzekwujemy tryb tylko do odczytu.
    conn.execute('PRAGMA query_only = ON')
    allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ,
               sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}
    def authorize(action, arg1, arg2, database, trigger):
        if action not in allowed or (action == sqlite3.SQLITE_FUNCTION and
                                     (arg2 or '').lower() == 'load_extension'):
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK
    conn.set_authorizer(authorize)
    cur = conn.execute(payload['query'])
    rows = [tuple(str(v) if isinstance(v, bytes) else v for v in row)
            for row in cur.fetchall()]
    print(json.dumps({'rows': rows, 'columns': [c[0] for c in cur.description]}, ensure_ascii=False))
except sqlite3.Error as exc:
    print(json.dumps({'error': str(exc)}, ensure_ascii=False))
finally:
    conn.close()
"""
    with tempfile.TemporaryDirectory(prefix="lb-sql-") as tmp:
        try:
            proc = worker_run([sys.executable, "-I", "-B", "-c", source],
                              cwd=tmp, timeout=timeout_s,
                              input=json.dumps({"setup": setup, "query": query}),
                              env=_clean_env(), **_limits_kwargs(512))
        except subprocess.TimeoutExpired:
            return {"passed": False, "output": f"TIMEOUT SQL po {timeout_s}s"}
        except (WorkerUnavailable, OSError) as exc:
            return {"passed": False, "blocked": True, "safe": False,
                    "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}"}
    if proc.returncode != 0:
        return {"passed": False, "output": f"błąd SQL workera: {(proc.stderr or '')[:400]}"}
    try:
        result = json.loads((proc.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"passed": False, "blocked": True,
                "output": "POMINIĘTO: INFRASTRUKTURA: nieczytelna odpowiedź workera SQL"}
    if "error" in result:
        return {"passed": False, "output": f"błąd SQL: {result['error']}"}
    rows = result.get("rows", [])
    columns = result.get("columns", [])
    for index, name in (required_columns or {}).items():
        if index < 0 or index >= len(columns) or str(columns[index]).casefold() != name.casefold():
            return {"passed": False, "output": f"kolumna {index + 1} powinna nazywać się {name}; otrzymano {columns}"}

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
    if not ordered and sorted(got, key=repr) == sorted(want, key=repr):
        return {"passed": True, "output": f"wynik zgodny (inna kolejność niż oczekiwana, {len(got)} wierszy)"}
    return {"passed": False, "output": f"oczekiwano {want[:5]}\notrzymano {got[:5]}"}


def _run_sql(query: str, setup: str, expected: list[tuple], timeout_s: int = 30, *, ordered: bool = False, required_columns: dict[int, str] | None = None) -> dict:
    from .sandbox import _stamp_policy
    return _stamp_policy(_run_sql_impl(query, setup, expected, timeout_s, ordered=ordered, required_columns=required_columns))

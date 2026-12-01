"""Realne uruchamianie SQL w PostgreSQL (przez PGlite/WASM) oraz kompilacja Kotlina.

Dlaczego tak:
  * `sqlite3` w Pythonie to standardowa biblioteka — zadania `dane` działają zawsze.
  * PostgreSQL **nie ma** serwera w tym środowisku (brak `psql`, `postgres`), ale jest
    `node` + PGlite, czyli prawdziwy PostgreSQL 18 skompilowany do WASM. To nie atrapa:
    okna, `generate_series`, `jsonb`, `RETURNING`, typy `numeric` działają jak w produkcji.
  * `kotlinc` leży w `tools/kotlinc` (pobrany raz), więc Kotlin też jest **realnie
    kompilowany i uruchamiany** na JVM, a nie oceniany po słowach kluczowych.

Brak narzędzia => `ToolchainMissing`, a nie 0 punktów. Zadanie jest wtedy pomijane
i nie wchodzi do mianownika (tak samo jak C/C++/Java bez kompilatora).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile

from .native import java_runtime_files, java_tools
from .util import truncate

MAX_OUTPUT = 2000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class ToolchainMissing(RuntimeError):
    """Brak node/kotlinc — to nie jest błąd modelu."""


def _which(*names: str) -> str | None:
    """Szuka narzędzia w PATH, a potem w `tools/` — jak `native._which`.

    Node pobrany przez `tools/Uruchom-Windows.bat` leży w `tools/node`, więc
    benchmark działa od razu, bez restartu konsoli po zmianie PATH.
    """
    from .native import _which as _which_global

    return _which_global(*names)


def pg_runner_path() -> str | None:
    """Ścieżka do runnera PGlite, jeśli jego pliki i paczka są na miejscu."""
    pg = os.path.join(ROOT, "tools", "pg")
    runner = os.path.join(pg, "run_sql.mjs")
    helper = os.path.join(pg, "plan_polynomial.mjs")
    pkg = os.path.join(pg, "node_modules", "@electric-sql", "pglite")
    if os.path.isfile(runner) and os.path.isfile(helper) and os.path.isdir(pkg):
        return runner
    return None


def kotlinc_path() -> str | None:
    """kotlinc z PATH albo z tools/kotlinc (pobrany lokalnie).

    Instalator nadaje bit wykonania na POSIX. Samo wykrywanie nic nie modyfikuje.
    """
    found = _which("kotlinc")
    if found:
        return found
    launcher = "kotlinc.bat" if os.name == "nt" else "kotlinc"
    local = os.path.join(ROOT, "tools", "kotlinc", "bin", launcher)
    if os.path.isfile(local) and (os.name == "nt" or os.access(local, os.X_OK)):
        return local
    return None


def toolchain_status() -> dict[str, dict]:
    node = _which("node")
    ktc = kotlinc_path()
    java, _ = java_tools()
    runner = pg_runner_path()
    return {
        "postgres": {"ok": bool(node and runner), "path": (node if (node and runner) else None),
                     "note": "PGlite/WASM" if (node and runner) else "brak node, runnera lub paczki PGlite"},
        "kotlin": {"ok": bool(ktc and java), "path": ktc,
                   "note": "kotlinc + JVM" if (ktc and java) else "brak kotlinc/java"},
    }


def _run(cmd: list[str], cwd: str, timeout_s: int, stdin_data: str | None = None,
         memory_mb: int | None = None, readonly: tuple[str, ...] = (),
         extra_env: dict[str, str] | None = None) -> dict:
    # (#90) PGlite/Kotlin: ta sama brama izolacji co Python/bash/RPC.
    from .sandbox import _limits_kwargs, require_host_isolation as _wymagaj
    _odmowa = _wymagaj()
    if _odmowa:
        return {"returncode": -1, "output": _odmowa["output"],
                "blocked": True, "isolated": False, "safe": False}

    from .sandbox import _clean_env, _stamp_policy, worker_run
    from .isolated_worker import WorkerUnavailable
    env = _clean_env({"PATH": os.environ.get("PATH", ""), "PYTHONIOENCODING": "utf-8",
                      **(extra_env or {})})
    ro = list(readonly)
    if os.name == "posix" and cmd and os.path.isabs(cmd[0]) and os.path.exists(cmd[0]):
        executable = os.path.realpath(cmd[0])
        cmd = [executable, *cmd[1:]]
        directory = os.path.dirname(executable)
        if os.path.basename(directory) == "bin" and directory != "/usr/bin":
            directory = os.path.dirname(directory)
        if os.path.commonpath((directory, os.path.realpath(cwd))) != os.path.realpath(cwd):
            ro.append(directory)
    limits = _limits_kwargs(memory_mb) if memory_mb else {}
    try:
        proc = worker_run(cmd, cwd=cwd, timeout=timeout_s, env=env, readonly=ro,
                          input=stdin_data, **limits)
    except subprocess.TimeoutExpired:
        return _stamp_policy({"returncode": -1, "output": f"TIMEOUT po {timeout_s}s", "safe": True})
    except (WorkerUnavailable, OSError) as exc:
        return _stamp_policy({"returncode": -1, "output": f"POMINIĘTO: INFRASTRUKTURA: {exc}",
                              "blocked": True, "isolated": False, "safe": False})
    out = ((proc.stdout or "") + (proc.stderr or "")).strip()
    return _stamp_policy({"returncode": proc.returncode, "output": truncate(out, MAX_OUTPUT),
                          "safe": True})


# --------------------------------------------------------------- PostgreSQL
def _run_postgres_impl(query: str, setup: str, expected: list[tuple], timeout_s: int = 60,
                       required_columns: dict[int, str] | None = None,
                       required_types: dict[int, tuple[int, ...]] | None = None,
                       require_series: bool = False) -> dict:
    """Wykonuje SELECT w prawdziwym PostgreSQL i porównuje wynik z oczekiwanym.

    `expected` to lista krotek — porównujemy wartości po normalizacji typów
    (numeric przychodzi jako napis, więc sprowadzamy do liczby, gdy się da).
    """
    import re

    if not query.strip():
        return {"passed": False, "output": "brak zapytania SQL"}
    # zapytanie modelu ma tylko czytać — bez DDL/DML, żeby nie zepsuć danych zadania
    if re.search(r"\b(drop|delete|update|insert|alter|create|truncate|grant|copy)\b", query, re.I):
        return {"passed": False, "output": "zapytanie musi być tylko do odczytu (SELECT)"}

    runner = pg_runner_path()
    node = _which("node")
    if not (runner and node):
        raise ToolchainMissing("brak node, runnera lub paczki PGlite (tools/pg)")

    payload = json.dumps({"setup": setup, "query": query, "requireGenerateSeries": require_series})
    # WASM rezerwuje duży obszar pamięci WIRTUALNEJ — RLIMIT_AS go ubija
    # ("WebAssembly.Memory(): could not allocate memory"). Jak przy JVM: sam timeout.
    # Katalog runnera/PGlite to kod projektu, nie katalog zadania: worker
    # dostaje go TYLKO do odczytu, a zapisuje w nowym katalogu tymczasowym.
    with tempfile.TemporaryDirectory(prefix="lb-pg-") as tmp:
        res = _run([node, runner], cwd=tmp, timeout_s=timeout_s,
                   stdin_data=payload, memory_mb=None,
                   readonly=(os.path.dirname(runner),))
    if res.get("blocked"):
        raise ToolchainMissing(res["output"])
    if res["returncode"] != 0:
        return {"passed": False, "output": res["output"][:600]}

    try:
        data = json.loads(res["output"].strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"passed": False, "output": f"nieczytelna odpowiedź runnera: {res['output'][:300]}"}

    if not data.get("ok"):
        return {"passed": False, "output": f"błąd PostgreSQL: {data.get('error', '')[:400]}"}

    if require_series and data.get("series_executed") is not True:
        return {"passed": False, "output": "nie potwierdzono wymaganej zależności od pg_catalog.generate_series w analizie planu"}

    columns = data.get("columns") or []
    types = data.get("types") or []
    for index, name in (required_columns or {}).items():
        if index >= len(columns) or columns[index] != name:
            return {"passed": False, "output": f"kolumna {index + 1}: wymagano aliasu {name!r}, otrzymano {columns}"}
    for index, allowed in (required_types or {}).items():
        if index >= len(types) or types[index] not in allowed:
            return {"passed": False, "output": f"kolumna {index + 1}: wymagano typu OID {allowed}, otrzymano {types}"}

    def norm_row(row) -> tuple:
        if isinstance(row, dict):
            vals = list(row.values())
        else:
            vals = list(row)
        out = []
        for v in vals:
            if v is None:
                out.append(None)
                continue
            if isinstance(v, bool):
                out.append(v)
                continue
            if isinstance(v, (int, float)):
                out.append(round(float(v), 6))
                continue
            s = str(v).strip()
            try:  # numeric/float przychodzą jako napisy
                out.append(round(float(s), 6))
            except ValueError:
                out.append(s)
        return tuple(out)

    got = [norm_row(r) for r in (data.get("rows") or [])][:50]
    want = [norm_row(r) for r in expected][:50]
    if got == want:
        # Komunikat jak w ścieżce `kind="sql"` — wcześniej było samo „PASS”, więc
        # w logu i raporcie nie było widać, ILE wierszy zwróciło zapytanie.
        # Dwie ścieżki SQL dawały różne szczegóły przy tym samym wyniku.
        return {"passed": True, "output": f"wynik zgodny ({len(got)} wierszy): {got[:5]}"}
    return {"passed": False, "output": f"oczekiwano {want[:10]}, otrzymano {got[:10]}"}


# ------------------------------------------------------------------- Kotlin
def _run_kotlin_impl(code: str, timeout_s: int = 40, main_class: str | None = None) -> dict:
    """Kompiluje kod Kotlina przez kotlinc i uruchamia na JVM."""
    ktc = kotlinc_path()
    java, _ = java_tools()
    if not (ktc and java):
        raise ToolchainMissing("brak kotlinc (tools/kotlinc) lub java w PATH")

    with tempfile.TemporaryDirectory(prefix="lb-kt-") as tmp:
        src = os.path.join(tmp, "Answer.kt")
        jar = os.path.join(tmp, "answer.jar")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(code)
        java_bin = os.path.dirname(os.path.realpath(java))
        java_home = os.path.dirname(java_bin) if os.path.basename(java_bin) == "bin" else None
        comp = _run([ktc, src, "-include-runtime", "-d", jar, "-nowarn"],
                    cwd=tmp, timeout_s=max(timeout_s, 180), memory_mb=None,
                    readonly=((java_home, *java_runtime_files(java))
                              if java_home and java_home != "/usr" else ()),
                    extra_env={"JAVA_HOME": java_home} if java_home else None)
        if comp.get("blocked"):
            raise ToolchainMissing(comp["output"])
        if comp["returncode"] != 0 or not os.path.isfile(jar):
            return {"passed": False, "stage": "kompilacja",
                    "output": f"KOMPILACJA NIEUDANA:\n{comp['output']}"}
        # JVM rezerwuje dużo pamięci wirtualnej — jak przy Javie, nie limitujemy RLIMIT_AS
        entry = ["-cp", jar, main_class] if main_class else ["-jar", jar]
        run = _run([java, "-XX:+UseSerialGC", "-Xmx256m", *entry],
                   cwd=tmp, timeout_s=timeout_s, memory_mb=None,
                   readonly=java_runtime_files(java))
        if run.get("blocked"):
            raise ToolchainMissing(run["output"])
        return {"passed": run["returncode"] == 0, "stage": "uruchomienie",
                "output": run["output"] or "(brak wyjścia)"}


def run_postgres(query: str, setup: str, expected: list[tuple], timeout_s: int = 60,
                 required_columns: dict[int, str] | None = None,
                 required_types: dict[int, tuple[int, ...]] | None = None,
                 require_series: bool = False) -> dict:
    from .sandbox import _stamp_policy
    return _stamp_policy(_run_postgres_impl(query, setup, expected, timeout_s, required_columns, required_types, require_series))


def run_kotlin(code: str, timeout_s: int = 40, main_class: str | None = None) -> dict:
    from .sandbox import _stamp_policy
    return _stamp_policy(_run_kotlin_impl(code, timeout_s, main_class))





def _direct_b_elvis(code: str) -> bool:
    """Wykrywa Elvis dla b oraz prostych aliasów b/b?.length (heurystyka)."""
    import re
    tokens = re.compile(r'"""[\s\S]*?"""|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//[^\n]*|/\*[\s\S]*?\*/')
    clean = tokens.sub(lambda m: re.sub(r'[^\n]', ' ', m.group()), code)
    # Tylko proste przypisania val: bez zgadywania wartości wywołań i bez
    # łączenia gałęzi. Kolejność deklaracji jest istotna.
    aliases = {'b'}
    declaration = re.compile(
        r'\bval[ \t]+([A-Za-z_]\w*)[ \t]*(?::[ \t]*[\w?.<>]+[ \t]*)?='
        r'[ \t]*\(*[ \t]*([A-Za-z_]\w*)[ \t]*(?:\?\.[ \t]*length)?[ \t]*\)*[ \t]*(?=[;\n}]|$)'
    )
    for assignment in declaration.finditer(clean):
        name, source = assignment.groups()
        if source in aliases:
            aliases.add(name)
    names = '|'.join(re.escape(name) for name in sorted(aliases, key=len, reverse=True))
    for match in re.finditer(r'(?<![\w.])(?:' + names + r')\s*(?:\?\.\s*length)?\s*\)*\s*\?:', clean):
        # `?: throw` / `?: error(...)` odrzuca null, nie podstawia wartości.
        rest = clean[match.end():].lstrip()
        if not re.match(r'(?:throw\b|error\s*\(|TODO\s*\()', rest):
            return True
    return False

def _kotlin_null_probe(code: str) -> str | None:
    """Podmienia dokładnie rozpoznane deklaracje; None oznacza brak sondy.

    To nie jest parser Kotlina: pomijamy niejednoznaczne deklaracje zamiast
    zgadywać ich zakres lub modyfikować napisy/komentarze.
    """
    import re
    tokens = re.compile(r'"""[\s\S]*?"""|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//[^\n]*|/\*[\s\S]*?\*/')
    clean = tokens.sub(lambda m: re.sub(r'[^\n]', ' ', m.group()), code)
    patterns = [
        (re.compile(r'(?m)^[ \t]*val[ \t]+a[ \t]*:[ \t]*String[ \t]*\?[ \t]*=[ \t]*(null)\b'), '"cztery"'),
        (re.compile(r'(?m)^[ \t]*val[ \t]+b[ \t]*:[ \t]*String[ \t]*\?[ \t]*=[ \t]*("kot")'), '"siedemn"'),
    ]
    changes = []
    for pattern, replacement in patterns:
        matches = [m for m in pattern.finditer(code) if clean[m.start():m.start(1)].strip()]
        if len(matches) != 1:
            return None
        changes.append((matches[0].start(1), matches[0].end(1), replacement))
    for start, end, replacement in sorted(changes, reverse=True):
        code = code[:start] + replacement + code[end:]
    return code


def evaluate_kotlin(task, code: str) -> tuple[float, str]:
    """Uruchom program, a jeśli zadanie wymaga, również test funkcji."""
    if task.key == "kt-null-safety" and _direct_b_elvis(code):
        return 0.0, "długość b nie może używać wartości zastępczej"
    ok, detail = check_stdout(run_kotlin(code), task.expected_stdout or [])
    if ok and task.key == "kt-null-safety":
        probe = _kotlin_null_probe(code)
        if probe is not None:
            ok, detail = check_stdout(run_kotlin(probe), ['6', '7'])
            if not ok:
                detail = 'wynik nie zależy poprawnie od wartości a i b: ' + detail
    if ok and task.key == "kt-when-wyrazenie" and task.kotlin_test_code:
        ok, detail = check_kotlin_ocena(code, task.kotlin_test_code)
    return (1.0 if ok else 0.0), detail

def check_kotlin_ocena(code: str, test_code: str) -> tuple[bool, str]:
    """Osobny proces JVM testuje funkcję; nie chroni przed manipulacją JVM."""
    import re
    package = re.search(r"(?m)^\s*package\s+([A-Za-z_][\w.]*)\s*(?:;|$)", code)
    name = ((package.group(1) + ".") if package else "") + "__LocalbenchOcenaProbe"
    probe = run_kotlin(code + "\n\n" + test_code, main_class=name)
    expected = ["ndst"] * 3 + ["dostateczny"] * 3 + ["dobry"] * 3 + ["celujacy"] * 3
    actual = [line.strip() for line in (probe.get("output") or "").splitlines()]
    if not probe.get("passed") or actual != expected:
        return False, "test funkcji ocena na zakresach i granicach: " + str(probe.get("output", ""))[:400]
    return True, "PASS"

def check_stdout(result: dict, expected_lines: list[str]) -> tuple[bool, str]:
    """Czy program wypisał dokładnie oczekiwane linie (tolerancja białych znaków)."""
    if not result.get("passed"):
        return False, result.get("output", "")[:600]
    from .util import line_matches

    got = [ln.strip() for ln in (result.get("output") or "").splitlines() if ln.strip()]
    want = [ln.strip() for ln in expected_lines if ln.strip()]
    # porównujemy linia-po-linii z pominięciem diakrytyków i kodowania konsoli:
    # „C++ działa” zalicza zadanie, które oczekuje „C++ dziala” (karałoby za polszczyznę)
    if len(got) >= len(want) and all(line_matches(g, w) for g, w in zip(got, want)):
        return True, "PASS"
    return False, f"oczekiwano {want}, otrzymano {got[:len(want)] or got}"

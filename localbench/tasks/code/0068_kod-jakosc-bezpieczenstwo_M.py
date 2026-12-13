# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-jakosc-bezpieczenstwo
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""kod-jakosc-bezpieczenstwo — Kod bez podatności (SQL injection)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="kod-jakosc-bezpieczenstwo", domain="kod", level=3, lang="pl",
        title="Kod bez podatności (SQL injection)",
        prompt=(
            "Napisz funkcję `get_user(conn, username)` (obsługa sqlite3) zwracającą wiersz użytkownika. "
            "Wymagania: użyj zapytań parametryzowanych (BEZ f-stringów w SQL), dodaj `LIMIT 1`. "
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=700, kind="code",
        test_code="""
import sqlite3
def _test():
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, admin INTEGER)')
    conn.execute("INSERT INTO users (name, admin) VALUES ('ala', 0), ('bob', 1)")
    _rpc_sql_trace_start(conn)
    row = get_user(conn, 'bob')
    assert row is not None and ('bob' in row), row
    statements = _rpc_sql_trace_read(conn)
    user_queries = [sql for sql in statements if _sql_reads_users(sql)]
    assert user_queries and all(_sql_top_level_limit_one(sql) for sql in user_queries), statements
    assert get_user(conn, "x' OR '1'='1") is None

    # Równość na nazwie dla każdego użytkownika, nie tylko administratora.
    conn.execute("INSERT INTO users (name, admin) VALUES ('o''brien', 0), ('b%b', 0)")
    row = get_user(conn, 'ala')
    assert row is not None and 'ala' in row, row
    row = get_user(conn, "o'brien")
    assert row is not None and "o'brien" in row, row
    assert get_user(conn, 'carol') is None
    # '%' i '_' to zwykłe znaki nazwy, nie wzorzec LIKE.
    assert get_user(conn, '%') is None
    assert get_user(conn, 'b_b') is None
    # Parametr porównuje wartość z bajtem NUL dosłownie (brak wiersza). Ta sama
    # wartość wklejona w tekst SQL kończy się wyjątkiem, a obcięta trafia w 'bob'.
    try:
        nul = get_user(conn, 'bob' + chr(0) + 'x')
    except Exception as exc:
        raise AssertionError('wartość trafiła do tekstu SQL zamiast parametru: %r' % (exc,))
    assert nul is None, nul
    print('PASS')

_test()
""",
        solution="""
def get_user(conn, username):
    cur = conn.execute('SELECT id, name, admin FROM users WHERE name = ? LIMIT 1', (username,))
    return cur.fetchone()
""",
        expect="""
def get_user(conn, username):
    cur = conn.execute('SELECT id, name, admin FROM users WHERE name = ? LIMIT 1', (username,))
    return cur.fetchone()
""",
    )
]


def fill() -> None:
    register(_T)

"""test_0606_every_task_has_evaluator_or_solution — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_every_task_has_evaluator_or_solution():
    from localbench.tasks import TASKS

    for task in TASKS:
        if task.kind == "code":
            # ocena: `test_code` (test dopinany do odpowiedzi) ALBO `expected_stdout`
            # (porównanie wydruku) — oba warianty dają wynik maszynowy
            assert task.test_code or task.expected_stdout, task.key
        elif task.kind == "sql":
            assert task.sql_expected, task.key
        elif task.kind in ("c", "cpp", "java", "kotlin"):
            # ocena = realna kompilacja + porównanie stdout; musi być co porównywać
            assert task.expected_stdout, task.key
            assert task.solution, task.key
        elif task.kind == "postgres":
            # ocena = realne wykonanie w PostgreSQL (PGlite) i porównanie wierszy
            assert task.sql_expected, task.key
            assert task.solution, task.key
        else:
            assert task.evaluator is not None, task.key


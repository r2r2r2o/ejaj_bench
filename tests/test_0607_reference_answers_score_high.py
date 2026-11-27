"""test_0607_reference_answers_score_high — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys
import pytest
pytestmark = [pytest.mark.slow, pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_reference_answers_score_high():
    """Wzorcowe odpowiedzi musza dawac pelny punkt - inaczej zadanie jest zepsute."""
    from localbench.quality import _evaluate
    from localbench.tasks import TASKS

    failures = []
    for task in TASKS:
        if task.solution:
            ans = task.solution
            if task.key in {
                "instrukcje-h-liczba-od-tylu", "instr-json", "instr-format-tabela",
                "adv-h-srednia-z-niczego", "algorytmika-h-zachlanne-nie-optymalne",
                "logika-u-zdanie-o-sobie", "llm-json-out", "fil-v-kwant-istnienie",
            }:
                # Grader ocenia podany układ tekstu, nie sztuczną oprawę kodu.
                answer = ans
            elif ans.lstrip().startswith("```"):
                answer = ans          # wzorzec już opakowany (hard_top.py) — nie dublujemy
            else:
                fence = {"code": "python", "sql": "sql", "cs": "csharp", "postgres": "sql",
                         "kotlin": "kotlin", "c": "c", "cpp": "cpp", "java": "java"}.get(task.kind, "python")
                answer = f"```{fence}\n{ans}\n```"
        elif task.expect:
            answer = task.expect
        else:
            continue
        # Brak toolchainu (INFRASTRUKTURA) to brak pomiaru, nie wynik.
        try:
            score, detail = _evaluate(task, answer)
        except Exception as exc:  # noqa: BLE001
            if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                continue
            raise
        if score < 0.8:
            failures.append((task.key, score, detail[:120]))
    assert not failures, failures


"""test_0626_wzorce_nowych_zadan_przechodza_a_negatywy_nie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wzorce_nowych_zadan_przechodza_a_negatywy_nie():
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    fenced = {"logo": "logo", "narzedzia": "bash", "struktury_danych": "python", "algorytmy": "python"}
    klucze = [
        "crypto-cezar", "crypto-rsa-wykladniki", "crypto-dh", "prob-sum-2-kostki", "prob-warunkowe-parzyste",
        "vec-iloczyn-wektorowy", "vec-rzut", "mat-mnozenie", "mat-macierz-odwrotna", "mat-wartosci-wlasne",
        "alg-dijkstra-wynik", "alg-onp", "ds-bst-przejscie", "linux-chmod-750", "tool-umask",
    ]
    for key in klucze:
        task = get_tasks(keys=[key])[0]
        answer = task.solution or task.expect
        if task.solution and task.kind == "code":
            answer = f"```python\n{task.solution}\n```"
        elif task.solution and task.domain == "logo":
            answer = f"```logo\n{task.solution}\n```"
        score, detail = _evaluate(task, answer)
        assert score >= 0.8, (key, score, detail)
        for neg in ("", "Nie wiem.", "Nie potrafię."):
            assert _evaluate(task, neg)[0] <= 0.34, (key, neg)


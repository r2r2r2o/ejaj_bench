"""test_0624_audyt_ocen_wykrywa_zle_odpowiedzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_audyt_ocen_wykrywa_zle_odpowiedzi():
    """Mutacja liczby w poprawnej odpowiedzi musi obniżyć ocenę."""
    from localbench.tasks import get_tasks

    numeric = get_tasks(keys=["mat-procent-odwrotny"])[0]
    assert numeric.evaluator("Cena: 80 zł")[0] == 1.0
    assert numeric.evaluator("Cena: 999 zł (x·1,2 = 96 → x = 80)")[0] == 0.0, "wynik z nawiasu nie może ratować odpowiedzi"

    keywords = get_tasks(keys=["llm-rag"])[0]
    assert keywords.evaluator(keywords.expect)[0] >= 0.8
    assert keywords.evaluator("RAG to fajna rzecz, polecam.")[0] <= 0.34


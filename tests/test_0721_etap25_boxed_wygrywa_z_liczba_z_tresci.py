"""test_0721_etap25_boxed_wygrywa_z_liczba_z_tresci — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_boxed_wygrywa_z_liczba_z_tresci():
    """`\\boxed{5}` przy oczekiwanej 2 to zero — nawet jeśli 2 jest w treści."""
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate

    task = {t.key: t for t in get_tasks(domains=["struktury_danych"])}["ds-kolejka-cykliczna"]
    odpowiedz = ("Kolejka ma head = 4 i tail = 1, możliwe są 2 elementy. Liczba elementów wynosi \\( 4 + 1 = 5 \\).\n\n"
                 "**Odpowiedź:**\n\\[\n\\boxed{5}\n\\]")
    assert _evaluate(task, odpowiedz)[0] == 0.0, "boxed musi wskazywać wynik, nie liczba z treści"


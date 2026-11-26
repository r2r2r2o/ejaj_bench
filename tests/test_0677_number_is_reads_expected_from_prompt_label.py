"""test_0677_number_is_reads_expected_from_prompt_label — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_number_is_reads_expected_from_prompt_label():
    """Etykieta z treści (`Format: `Suma: <liczba>``) trafia do evaluatora automatycznie."""
    from localbench.tasks import get_tasks

    T = {t.key: t for t in get_tasks()}
    assert T["u-top-cyfry-2-1000"].answer_label == "Suma:"
    assert T["rozum-ciag"].answer_label == "Następna:"
    assert T["mat-dzialania"].answer_label == "Wynik:"
    # evaluator widzi etykietę (params to ten sam słownik, nie kopia)
    assert T["u-top-cyfry-2-1000"].evaluator.params["label"] == "Suma:"
    # „w formacie `X.XX`” to proza, nie etykieta
    assert T["rozum-srednia"].answer_label is None


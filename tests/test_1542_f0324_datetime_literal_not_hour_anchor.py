"""test_1542_f0324_datetime_literal_not_hour_anchor — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0324_datetime_literal_not_hour_anchor():
    # Sam literał datetime z promptu nie może łapać grupy godzinowej.
    t = get_task("edge-timezone")
    assert _evaluate(t, "datetime(2026, 3, 29, 2, 30) w strefie Europe/Warsaw")[0] <= 0.5


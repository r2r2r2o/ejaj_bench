"""test_1541_f0324_english_gap_accepted — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0324_english_gap_accepted():
    t = get_task("edge-timezone")
    en = (
        "The gap from 02:00 through 02:59:59 does not exist; store "
        "timezone-aware UTC and convert to local only for display."
    )
    assert _evaluate(t, en)[0] >= 2 / 3


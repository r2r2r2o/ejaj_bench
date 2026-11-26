"""test_1550_f0365_single_line_capped — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0365_single_line_capped():
    t = get_task("wiedza-informatyka")
    one = (
        "1) idempotentność, wielokrotny ten sam skutek; 2) O(n log n) wzrost "
        "operacji; 3) indeks szuka w strukturze."
    )
    assert _evaluate(t, one)[0] <= 0.5


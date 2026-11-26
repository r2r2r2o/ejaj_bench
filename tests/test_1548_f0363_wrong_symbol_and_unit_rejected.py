"""test_1548_f0363_wrong_symbol_and_unit_rejected — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0363_wrong_symbol_and_unit_rejected():
    # FP z review: dwie złe linie przy dobrej trzeciej nie dają całości.
    t = get_task("wiedza-nauka")
    assert _evaluate(t, "1) P\n2) dżul\n3) bilion")[0] < 2 / 3


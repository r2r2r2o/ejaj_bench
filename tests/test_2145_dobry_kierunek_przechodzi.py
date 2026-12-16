"""test_2145_dobry_kierunek_przechodzi — wyodrębnione z tests/test_shard10_f0517_star_arrow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-model-gwiazda")


def test_dobry_kierunek_przechodzi():
    odp = ("Schemat gwiazdy: rozdzielenie faktów i wymiarów zmniejsza duplikację opisów. "
           "Relacja jeden do wielu, wymiar po stronie 1, "
           "filtr płynie od wymiaru do faktu (single).")
    assert _evaluate(TASK, odp)[0] == 1.0


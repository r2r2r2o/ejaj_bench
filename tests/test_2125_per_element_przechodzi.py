"""test_2125_per_element_przechodzi — wyodrębnione z tests/test_shard10_f0512_linq_counts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-u-linq-lazy")


GOOD = ("Dwa wyliczenia zapytania, ale predykat dla każdego elementu: N+(N+1) wywołań, "
        "bo LINQ odroczone (deferred). A i b różnią się bo zmienił się stan źródła. "
        "ToList() materializuje (bufor). Wykrycie: licznik w lambda albo miniprofiler.")


def test_per_element_przechodzi():
    assert _evaluate(TASK, GOOD)[0] == 1.0


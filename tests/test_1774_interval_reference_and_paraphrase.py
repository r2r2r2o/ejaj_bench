"""test_1774_interval_reference_and_paraphrase — wyodrębnione z tests/test_shard09_f0438_units_interval_tuple.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_interval_reference_and_paraphrase():
    t = get_task('stat-hard-6-przedzial')
    assert _evaluate(t, t.solution or '')[0] == 1.0
    para = ('Odpowiedź B. Przedział ufności to własność procedury: parametr jest '
            'ustaloną liczbą, a losowy jest przedział — przy wielokrotnym powtarzaniu '
            '95% tak zbudowanych przedziałów pokryje parametr. To przedział dla '
            'średniej, nie rozstęp obserwacji ani przedział dla pojedynczych wyników.')
    assert _evaluate(t, para)[0] == 1.0


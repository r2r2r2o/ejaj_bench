"""test_1840_references_full_credit — wyodrębnione z tests/test_shard09_f0455_invariants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_references_full_credit():
    for key in ('logo-v-dwiesciezny-prostokat', 'logo-u-gwiazda-zmienna',
                'logo-u-drzewo-binarne'):
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key


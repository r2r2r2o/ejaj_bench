"""test_1841_prompts_partial — wyodrębnione z tests/test_shard09_f0455_invariants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


def test_prompts_partial():
    for key in ('logo-v-dwiesciezny-prostokat', 'logo-u-gwiazda-zmienna',
                'logo-u-drzewo-binarne'):
        t = get_task(key)
        assert _evaluate(t, t.prompt or '')[0] < PASS, key


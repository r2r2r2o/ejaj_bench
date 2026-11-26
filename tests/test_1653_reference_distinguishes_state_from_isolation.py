"""test_1653_reference_distinguishes_state_from_isolation — wyodrębnione z tests/test_shard09_f0401_backend_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

KEY = 'terraform-u-srodowiska-jeden-kod'


def test_reference_distinguishes_state_from_isolation():
    t = get_task(KEY)
    assert 'RAMACH JEDNEJ' in (t.solution or '')
    assert 'IZOLACJ' in (t.solution or '')


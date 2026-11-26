"""test_1619_state_partial_proposition_partial_credit — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_state_partial_proposition_partial_credit():
    assert _evaluate(get_task('tf-state'), 'Stan trzymaj w zdalnym backendzie S3.')[0] == 0.33


"""test_0490_sequence_valid_explanations — wyodrębnione z tests/test_audit_replay_0257_0261.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('reason',[
 'Wyrazy to kolejne liczby n*(n+1), zatem 6*7 = 42.',
 'Różnice wynoszą 4, 6, 8, 10, 12 i rosną o dwa.',
 'Różnice rosną o dwa, dlatego dodajemy dwanaście do trzydziestu.',
])
def test_sequence_valid_explanations(reason):
    assert _evaluate(get_task('rozum-ciag'),'Następna: 42\n'+reason)[0]==1


"""test_1617_state_natural_prose_full_credit — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

STATE_PROSE = (
    "Stan powinien być w zdalnym backendzie, żeby cały zespół dzielił jeden stan. "
    "Blokada serializuje zapisy i bez niej równoległe uruchomienia psują stan. "
    "Plik stanu trzeba szyfrować, a sekretne dane trzymać poza stanem."
)


def test_state_natural_prose_full_credit():
    assert _evaluate(get_task('tf-state'), STATE_PROSE)[0] == 1.0


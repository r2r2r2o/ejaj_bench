"""test_1850_pen_position_only_full_credit — wyodrębnione z tests/test_shard09_f0456_heading_position.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_pen_position_only_full_credit():
    valid = ('Grubość pióra (setpensize) nie zmienia toru żółwia ani pozycji końcowej — '
             'pozycja zależy od sumy wektorów kroków, a nie od wyglądu linii.')
    assert _evaluate(get_task('logo-h-grubosc-piora'), valid)[0] == 1.0


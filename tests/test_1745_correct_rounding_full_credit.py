"""test_1745_correct_rounding_full_credit — wyodrębnione z tests/test_shard09_f0428_gambler_ruin.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prawd-u-ruina-gracza'


POPR = ('Błądzenie z barierami pochłaniającymi 0 i 20 (ruina gracza, absorb). q/p = 0,55/0,45 ≈ 1,22; '
        'P = (1-1,222^10)/(1-1,222^20) ≈ 0,1185, czyli około 12% (11,9%). Potęga rośnie wykładniczo, '
        'więc wynik zależy od kapitału startowego — mały bufor szybko wypada.')


def test_correct_rounding_full_credit():
    assert _evaluate(get_task(KEY), POPR)[0] == 1.0


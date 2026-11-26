"""test_1741_correct_posteriors_full_credit — wyodrębnione z tests/test_shard09_f0427_conditioning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'prawd-u-warunkowanie-na-niezajsciu'


B = 'prawd-u-warunkowanie-na-sumie'


POPR_A = ('Druga nie była czarna, czyli była biała — warunkowanie odwrotne. Zostały 2 białe z 4 kul, '
          'więc P = 1/2, a nie 3/5. Wiedza o drugim losowaniu zmienia rozkład pierwszego (Bayes), '
          'a losowanie bez zwracania wiąże kolejność wyników.')


POPR_B = ('Sum dających 8 jest pięć par: (2,6),(3,5),(4,4),(5,3),(6,2). Tylko (3,5) ma trójkę, '
          'więc pod warunkiem sumy P = 1/5 = 0,2 — więcej niż 1/6. Warunkowanie na sumie wiąże rzuty; '
          'względem wszystkich 36 par część to 1/36 z 5/36.')


def test_correct_posteriors_full_credit():
    assert _evaluate(get_task(A), POPR_A)[0] == 1.0
    assert _evaluate(get_task(B), POPR_B)[0] == 1.0


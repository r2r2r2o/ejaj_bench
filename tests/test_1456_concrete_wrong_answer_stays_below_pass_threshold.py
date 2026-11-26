"""test_1456_concrete_wrong_answer_stays_below_pass_threshold — wyodrębnione z tests/test_shard08_false_positive_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('prog-http','301: Przekierowanie trwałe, np. adres.\n401: Uwierzytelnienie jest poprawne, np. klient ma prawidłowy token, ale brak dostępu.\n403: Brak uprawnień np. dla klienta.\n429: Za wiele żądań np. limit.'),
 ('basic-pierwiastek-h2o','Wzór: H2O, Masa: -18 u'),
 ('basic-pierwiastek-h2o','Wzór: H2O, Masa: 18 u; Masa: 180 u'),
 ('basic-jednostki','1) -1000, 2) 3600, 3) -1000'),
 ('mat-rzad','rząd = 2; prawdziwy rząd = 3'),
 ('pl-antonimy','gorący - nie zimny\nciężki - nie lekki\nwcześnie - nie późno\notwierać - nie zamykać'),
])
def test_concrete_wrong_answer_stays_below_pass_threshold(key,answer):
 assert _evaluate(get_task(key),answer)[0] < PASS_THRESHOLD


"""Kontrprzykłady wykryte po poprzednim raporcie i pozytywne kontrole."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import PASS_THRESHOLD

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


def test_signed_temperature_with_space():
 a='735,5 W; 1024 B binarnie; - 273,15 °C'
 assert _evaluate(get_task('wiedza-h-przeliczniki'),a)[0]==1

@pytest.mark.parametrize('key',['prog-http','basic-pierwiastek-h2o','basic-jednostki','mat-rzad','pl-antonimy','wiedza-h-przeliczniki'])
def test_reference_unchanged(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

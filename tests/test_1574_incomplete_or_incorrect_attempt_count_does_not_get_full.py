"""test_1574_incomplete_or_incorrect_attempt_count_does_not_get_full — wyodrębnione z tests/test_shard08_retry_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('replacement',[
 'to maksymalnie trzy ponowienia, czyli trzy próby łącznie',
 'to maksymalnie trzy próby w sumie',
 'to trzy ponowienia',
 'to 3 retries oraz numer 4 jest nieistotny',
 '3 retry, lecz 4 próby nie występują nigdy',
 'cztery łączne próby to niepoprawny wniosek',
])
def test_incomplete_or_incorrect_attempt_count_does_not_get_full(replacement):
 t=get_task('gh-znajdz-mechanizm-retry')
 s=t.solution.split('Sesję konfiguruje')[0]+'Sesję konfiguruje się przez HTTPAdapter(max_retries=Retry(total=3)): '+replacement+'.'
 assert _evaluate(t,s)[0] < PASS_THRESHOLD


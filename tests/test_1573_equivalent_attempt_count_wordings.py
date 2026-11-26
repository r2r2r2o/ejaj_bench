"""test_1573_equivalent_attempt_count_wordings — wyodrębnione z tests/test_shard08_retry_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('phrase',[
 'trzy ponowienia i cztery próby łącznie',
 '3 ponowienia i 4 próby łącznie',
 'maksymalna liczba wszystkich prób wynosi cztery',
 'łącznie wykonane zostaną co najwyżej cztery żądania',
])
def test_equivalent_attempt_count_wordings(phrase):
 t=get_task('gh-znajdz-mechanizm-retry')
 s=t.solution.split('Sesję konfiguruje')[0]+'Sesję konfiguruje się przez HTTPAdapter(max_retries=Retry(total=3)): '+phrase+'.'
 assert _evaluate(t,s)[0]==1


"""F0323: przy Retry(total=3) rozróżnij liczbę ponowień i prób."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.scoring import effective_score


def test_reference_and_prompt_specify_fixed_configuration():
 t=get_task('gh-znajdz-mechanizm-retry')
 assert 'Retry(total=3)' in t.prompt
 assert _evaluate(t,t.solution)[0]==1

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
 assert effective_score(_evaluate(t,s)[0])==0

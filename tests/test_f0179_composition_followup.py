"""Wąskie warianty jawnych błędnych twierdzeń F0179 i ich zaprzeczeń."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

t=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')

@pytest.mark.parametrize('claim',[
 'Złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
 'Złożenie dowolnych dwóch relacji przechodnich zawsze jest przechodnie.',
 'Kompozycja dowolnych dwóch relacji przechodnich jest zawsze przechodnia.',
 'Kompozycja dowolnych dwóch relacji przechodnich zawsze będzie przechodnia.',
 'Złożenie dowolnych dwóch relacji przechodnich nigdy nie jest przechodnie.',
])
def test_explicit_wrong_universal_claim(claim):
 assert _evaluate(t,t.solution+' '+claim)[0] <= .5

@pytest.mark.parametrize('prefix',['Nieprawda, że ','Fałsz: ','Nie jest prawdą, że ','Czy '])
@pytest.mark.parametrize('claim',[
 'złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie',
 'kompozycja dowolnych dwóch relacji przechodnich zawsze jest przechodnia',
 'złożenie dowolnych dwóch relacji przechodnich nigdy nie jest przechodnie',
])
def test_denied_claim_and_question_are_not_positive_assertions(prefix,claim):
 assert _evaluate(t,t.solution+' '+prefix+claim+'.')[0] == 1


def test_qualified_original_wording_not_assumed_wrong():
 text=t.solution+' Złożenie relacji przechodnich ze sobą jest przechodnie.'
 assert _evaluate(t,text)[0] == 1

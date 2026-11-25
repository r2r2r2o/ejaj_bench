"""Kilka kolejnych stwierdzeń z findings; nie uogólniać na całą semantykę."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.scoring import effective_score

CASES=[
 ('wiedza-h-skala-log','Zmiana 3 dB podwaja subiektywną głośność.'),
 ('wiedza-h-skala-log','60 dB jest 1000 razy głośniejsze subiektywnie.'),
 ('xml-v-xsd-sequence-all','All we wszystkich wersjach XSD ma maxOccurs tylko 1.'),
 ('vb-podstawy','Dim bez As nigdy nie kompiluje się.'),
 ('vb-h-option-strict','Każdy napis zawsze powoduje wyjątek.'),
 ('vb-u-linq-odroczone','IEnumerable zawsze gwarantuje odroczone wykonanie.'),
 ('vb-u-struktura-kopia','List(Of Integer) zawsze wywołuje boxing.'),
 ('vb-u-watki-a-forma','Invoke zawsze tworzy uchwyt.'),
]
@pytest.mark.parametrize('key,false',CASES)
def test_explicit_false_claim_is_below_threshold(key,false):
 t=get_task(key);assert effective_score(_evaluate(t,t.solution+'\n'+false)[0])==0

@pytest.mark.parametrize('key,false',CASES)
def test_explicit_rejection_does_not_trigger_guard(key,false):
 t=get_task(key);assert _evaluate(t,t.solution+'\nFałsz: '+false)[0]==1

@pytest.mark.parametrize('key',sorted({key for key,_ in CASES}))
def test_reference(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

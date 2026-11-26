"""test_1446_explicit_false_claim_is_below_threshold — wyodrębnione z tests/test_shard08_contradictions_second_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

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
 t=get_task(key);assert _evaluate(t,t.solution+'\n'+false)[0] < PASS_THRESHOLD


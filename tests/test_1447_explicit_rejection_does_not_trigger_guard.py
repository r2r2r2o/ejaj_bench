"""test_1447_explicit_rejection_does_not_trigger_guard — wyodrębnione z tests/test_shard08_contradictions_second_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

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
def test_explicit_rejection_does_not_trigger_guard(key,false):
 t=get_task(key);assert _evaluate(t,t.solution+'\nFałsz: '+false)[0]==1


"""test_0455_lora_passive_swapped_roles — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'LoRA to macierze A i B r=16. Zamrożone są adaptery, a wszystkie bazowe wagi są trenowane. QLoRA: NF4 4-bit, redukcja poniżej 1%.',
 'LoRA to macierze A i B r=16. Adaptery są zamrożone, a bazowe wagi są trenowane. QLoRA: NF4 4-bit, redukcja poniżej 1%.',
])
def test_lora_passive_swapped_roles(answer):
    assert _evaluate(get_task('llm-lora'),answer)[0]<2/3


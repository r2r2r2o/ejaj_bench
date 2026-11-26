"""test_1259_shard05_lora — wyodrębnione z tests/test_shard05_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_shard05_lora():
    t = get_task('llm-lora')
    bad = 'LoRA dodaje niskorzędowe macierze A i B o rangi r=16, zamraża adaptery, a trenuje wszystkie bazowe wagi. QLoRA kwantyzuje bazę do 4 bitów NF4. W LoRA trenowane jest 100% parametrów bazowych, a nie mniej niż 1%.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Nie trenuje bazowych wag.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5


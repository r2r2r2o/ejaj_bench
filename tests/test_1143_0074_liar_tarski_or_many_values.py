"""test_1143_0074_liar_tarski_or_many_values — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0074_liar_tarski_or_many_values():
    task = get_task('fil-v-paradoks-klamcy-formalnie')
    tarski = 'Z L ↔ ¬L wynika sprzeczność: prawdziwość L implikuje fałszywość i odwrotnie. Odrzucamy semantyczną domkniętość: predykat prawdy dla języka L wolno formułować tylko w bogatszym metajęzyku, jak u Tarskiego.'
    assert _evaluate(task, tarski)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


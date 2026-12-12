"""test_1149_0003_instruction_constraints — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0003_instruction_constraints():
    task = get_task('instr-u-kazde-zdanie-inne')
    good = 'Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, good.replace('Dobre plany', 'Autorskie plany'))[0] == 0.8
    assert _evaluate(task, good.replace('rytm zadań', 'rytm pracy w domu'))[0] == 0.8
    assert _evaluate(task, good.replace('przynoszą efekty', 'dają rezultat'))[0] == 0.8
    assert _evaluate(task, good + ' Kolejne zdanie.')[0] == 0.6
    assert _evaluate(task, task.prompt)[0] == 0


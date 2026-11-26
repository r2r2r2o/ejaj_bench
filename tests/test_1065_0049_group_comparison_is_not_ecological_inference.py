"""test_1065_0049_group_comparison_is_not_ecological_inference — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0049_group_comparison_is_not_ecological_inference():
    task = get_task('blad-naleznosc-do-grupy')
    answer = ('Pierwszy problem to niereprezentatywny dobór: jedna dzielnica nie reprezentuje '
              'miasta B, więc próbki opisują nieporównywalne populacje. Drugi problem to '
              'wnioskowanie o jakości dojazdu z samych przeciętnych czasów bez opisu zmienności '
              'i niepewności oszacowania. Potrzebne są mediana, kwartyle, odchylenie standardowe, '
              'kształt rozkładu i porównywalne obszary oraz sposób losowania próby.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert 'ekologiczny' not in task.solution.lower()


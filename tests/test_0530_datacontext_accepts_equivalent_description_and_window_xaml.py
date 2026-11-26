"""test_0530_datacontext_accepts_equivalent_description_and_window_xaml — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_datacontext_accepts_equivalent_description_and_window_xaml():
    key = 'wpf-datacontext'
    explanation = ('DataContext przechowuje dane dla elementów UI, umożliwiając powiązanie '
                   'danych z widokami. Dane są dziedziczone przez elementy potomne.')
    xaml = '\n<Window.DataContext><local:MainViewModel /></Window.DataContext>'
    assert grade(key, explanation + xaml) == 1.0
    assert grade(key, explanation.replace('są dziedziczone', 'nie są dziedziczone') + xaml) < PASS_THRESHOLD
    assert grade(key, explanation + '\n<Button.DataContext><local:MainViewModel /></Button.DataContext>') < 1.0


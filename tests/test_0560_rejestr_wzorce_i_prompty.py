"""test_0560_rejestr_wzorce_i_prompty — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key, text):
    return _evaluate(get_task(key), text)[0]


def test_rejestr_wzorce_i_prompty():
    keys = ('ds-zlozonosc-operacji', 'basic-fiz-jednostka-sily', 'ds-trie',
            'ds-avl-rotacja', 'rozum-logika', 'fiz-v-praca-przy-rozciaganiu-sprezyny',
            'ml-precision-recall', 'wpf-binding', 'wpf-h-konwersja-wartosci',
            'winforms-zdarzenie-click')
    for key in keys:
        task = get_task(key)
        assert score(key, task.solution) == 1, key
        assert score(key, task.prompt) < 0.5, key


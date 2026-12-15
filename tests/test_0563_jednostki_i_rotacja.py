"""test_0563_jednostki_i_rotacja — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, text):
    return _evaluate(get_task(key), text)[0]


def test_jednostki_i_rotacja():
    assert score('basic-fiz-jednostka-sily', 'Siła: niuton, Energia: dżul, Moc: wat') == 1
    assert score('basic-fiz-jednostka-sily', 'Siła: dżul, Energia: wat, Moc: niuton') == 0
    assert score('ds-avl-rotacja', 'Korzeń: 20, rotacja: w prawo') == 1
    assert score('ds-avl-rotacja', 'Korzeń: 20, rotacja: w lewo') == 0.5


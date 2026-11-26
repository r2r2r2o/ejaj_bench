"""test_0564_wpf_i_click — wyodrębnione z tests/test_integracja_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, text):
    return _evaluate(get_task(key), text)[0]


def test_wpf_i_click():
    assert score('wpf-binding', '<TextBox Text="{Binding Nazwa, Mode=OneWay}" />; ViewModel INotifyPropertyChanged.') < 2/3
    assert score('winforms-zdarzenie-click', 'przycisk.Click += (s, e) => {};') == 1
    assert score('winforms-zdarzenie-click', 'przycisk.Click += (s, s) => {};') < 2/3


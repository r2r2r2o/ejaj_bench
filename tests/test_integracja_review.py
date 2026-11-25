"""Regresje rzeczywistego rejestru; tekstowe heurystyki mają ograniczony zakres."""
import pytest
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


@pytest.mark.parametrize('answer', [
    'a: O(1), b: O(log(n)), c: O(n)',
    'a: O(1), b: O(log_2(n)), c: O(n)',
    'a: O(1), b: O(log₂ n), c: O(n)',
])
def test_zlozonosc_poprawne(answer):
    assert score('ds-zlozonosc-operacji', answer) == 1


@pytest.mark.parametrize('answer', [
    'a: O(1), b: O(1/log n), c: O(n)',
    'a: O(log n), b: O(1), c: O(n)',
    'a: O(1), b: O(log log n), c: O(n)',
    'a: O(1), b: O(log n), b: O(1), c: O(n)',
])
def test_zlozonosc_bledne(answer):
    assert score('ds-zlozonosc-operacji', answer) == 0


def test_jednostki_i_rotacja():
    assert score('basic-fiz-jednostka-sily', 'Siła: niuton, Energia: dżul, Moc: wat') == 1
    assert score('basic-fiz-jednostka-sily', 'Siła: dżul, Energia: wat, Moc: niuton') == 0
    assert score('ds-avl-rotacja', 'Korzeń: 20, rotacja: w prawo') == 1
    assert score('ds-avl-rotacja', 'Korzeń: 20, rotacja: w lewo') == 0


def test_wpf_i_click():
    assert score('wpf-binding', '<TextBox Text="{Binding Nazwa, Mode=OneWay}" />; ViewModel INotifyPropertyChanged.') < 2/3
    assert score('winforms-zdarzenie-click', 'przycisk.Click += (s, e) => {};') == 1
    assert score('winforms-zdarzenie-click', 'przycisk.Click += (s, s) => {};') < 2/3

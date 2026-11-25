"""Regresja F0419: deepcopy z memo nie zapętla się na cyklach.

Wzorzec twierdził jednocześnie, że deepcopy „może się zapętlić" i że
„radzi sobie przez memo" — kontrola pokazuje niezależną kopię
zachowującą cykl. Pliki/gniazda kończą się TypeError, nie własnym
__deepcopy__. Grader wymaga nazwania memo/cykli.
"""
import copy
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-v-kopiowanie-obiektu'
NO_CYCLES = ('Płytka kopia współdzieli zagnieżdżone wewnętrzne obiekty — ten sam obiekt. '
             'Deepcopy kopiuje głęboko całe drzewo. Shallow wystarcza dla niemutowalnych, '
             'deepcopy konieczna przy mutowalnych. Najlepiej struktury niezmienne, immutable.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert 'może się zapętlić' not in (t.solution or '')

def test_deepcopy_preserves_cycle_via_memo():
    cyc = [1, 2]
    cyc.append(cyc)
    cp = copy.deepcopy(cyc)
    assert cp is not cyc and cp[2] is cp and cp[:2] == [1, 2]

def test_deepcopy_of_file_raises_typeerror(tmp_path):
    with (tmp_path / 'file.txt').open('w', encoding='utf-8') as file:
        try:
            copy.deepcopy(file)
        except TypeError:
            return
    raise AssertionError('deepcopy pliku powinno rzucić TypeError')

def test_answer_without_cycles_loses_memo_group():
    assert _evaluate(get_task(KEY), NO_CYCLES)[0] == 0.83

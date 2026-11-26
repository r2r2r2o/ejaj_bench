"""test_1717_answer_without_cycles_loses_memo_group — wyodrębnione z tests/test_shard09_f0419_deepcopy_memo.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-v-kopiowanie-obiektu'


NO_CYCLES = ('Płytka kopia współdzieli zagnieżdżone wewnętrzne obiekty — ten sam obiekt. '
             'Deepcopy kopiuje głęboko całe drzewo. Shallow wystarcza dla niemutowalnych, '
             'deepcopy konieczna przy mutowalnych. Najlepiej struktury niezmienne, immutable.')


def test_answer_without_cycles_loses_memo_group():
    assert _evaluate(get_task(KEY), NO_CYCLES)[0] == 0.83


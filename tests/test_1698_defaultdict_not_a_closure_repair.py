"""test_1698_defaultdict_not_a_closure_repair — wyodrębnione z tests/test_shard09_f0414_closure_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-domkniecie-petla-pozniej'


DEFAULTDICT_REPAIR = ('Późne wiązanie: domknięcie pamięta zmienną i ze wspólnego zakresu. '
                      'Domyślny argument obliczany od razu przy tworzeniu zamraża wartość. '
                      'Domyślna lista jest mutowalna i współdzielona między wywołaniami. '
                      'Jako naprawę proponuję defaultdict.')


def test_defaultdict_not_a_closure_repair():
    # Skala karty zmieniła się w partii 1045–1119; ta odpowiedź nadal nie jest pełna.
    assert _evaluate(get_task(KEY), DEFAULTDICT_REPAIR)[0] < 1


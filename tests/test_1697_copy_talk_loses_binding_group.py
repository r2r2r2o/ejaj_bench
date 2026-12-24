"""test_1697_copy_talk_loses_binding_group — wyodrębnione z tests/test_shard09_f0414_closure_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-domkniecie-petla-pozniej'


COPY_TALK = ('Późne wiązanie: domknięcie pamięta zmienną i ze wspólnego zakresu, więc daje 4. '
             'lambda i=i działa, bo każda dostaje własną kopię wartości. '
             'Domyślna lista jest mutowalna i współdzielona między wywołaniami. '
             'Alternatywa: fabryka funkcji albo partial.')


def test_copy_talk_loses_binding_group():
    # Skala karty zmieniła się w partii 1045–1119; ta odpowiedź nadal nie jest pełna.
    assert _evaluate(get_task(KEY), COPY_TALK)[0] < 1


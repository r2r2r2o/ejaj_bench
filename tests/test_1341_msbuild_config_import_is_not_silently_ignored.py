"""test_1341_msbuild_config_import_is_not_silently_ignored — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_msbuild_config_import_is_not_silently_ignored():
    base=get_task('msbuild-config').solution
    answer=base.replace('</Project>','<Import Project="external.props" /></Project>')
    assert score('msbuild-config',answer)==0


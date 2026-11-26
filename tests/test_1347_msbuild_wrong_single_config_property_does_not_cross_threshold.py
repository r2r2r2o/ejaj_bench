"""test_1347_msbuild_wrong_single_config_property_does_not_cross_threshold — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_msbuild_wrong_single_config_property_does_not_cross_threshold():
    answer=get_task('msbuild-config').solution.replace('<DebugType>none</DebugType>','<DebugType>portable</DebugType>')
    assert score('msbuild-config',answer) < PASS_THRESHOLD


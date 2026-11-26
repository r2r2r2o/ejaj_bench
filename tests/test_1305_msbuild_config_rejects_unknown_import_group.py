"""test_1305_msbuild_config_rejects_unknown_import_group — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_config_rejects_unknown_import_group():
    task=get_task('msbuild-config')
    bad=task.solution.replace('</Project>', '<ImportGroup><Import Project="override.props" /></ImportGroup></Project>')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail


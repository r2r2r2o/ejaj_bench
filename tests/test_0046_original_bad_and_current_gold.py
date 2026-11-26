"""test_0046_original_bad_and_current_gold — wyodrębnione z tests/test_audit_ds_guard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

payload=json.loads((Path(__file__).parent/'f0254_0256_original_answers.json').read_text())


KEYS={'F0254':'ds-u-indeks-a-zapytania','F0255':'ds-u-ranking-na-zywo','F0256':'ds-h-tablica-mieszajaca-kolizje'}


@pytest.mark.parametrize('fid', list(KEYS))
def test_original_bad_and_current_gold(fid):
    task=get_task(KEYS[fid])
    assert _evaluate(task,payload[fid])[0]<2/3
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<.5


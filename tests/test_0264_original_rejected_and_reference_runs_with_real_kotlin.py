"""test_0264_original_rejected_and_reference_runs_with_real_kotlin — wyodrębnione z tests/test_audit_kotlin_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import native_ext
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0043_f0045_original.json').read_text())


pytestmark=pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc')


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_original_rejected_and_reference_runs_with_real_kotlin(case):
    task=get_task(case['key'])
    bad,detail=_evaluate(task,'```kotlin\n'+case['answer']+'\n```')
    assert bad==0,detail
    good,detail=_evaluate(task,'```kotlin\n'+task.solution+'\n```')
    assert good==1,detail


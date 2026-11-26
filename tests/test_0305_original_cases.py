"""test_0305_original_cases — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil
from pathlib import Path
import json

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


cases=json.loads((Path(__file__).parent/'f0194_f0196_original_answers.json').read_text())


@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_cases(case):
    task=get_task(case['key'])
    fail=(case['finding']=='F0194' and case['label']=='pending_original_sql_reference') or case['label'] in ('no_required_generate_series','text_type_and_wrong_column_aliases')
    assert _evaluate(task,case['answer'])[0]==(0 if fail else 1)


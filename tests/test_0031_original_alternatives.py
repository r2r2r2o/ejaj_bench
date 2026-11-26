"""test_0031_original_alternatives — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

good=json.loads((Path(__file__).parent/'f0215_original_answers.json').read_text())


@pytest.mark.parametrize('case',good,ids=lambda c:c['label'])
def test_original_alternatives(case):
 assert _evaluate(get_task(case['key']),case['answer'])[0]==1


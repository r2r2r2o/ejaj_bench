"""test_0030_original_bad_and_reference — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

bad=json.loads((Path(__file__).parent/'f0214_original_answers.json').read_text())


@pytest.mark.parametrize('key',['tool-tar-archiwum','tool-curl-json','tool-docker-podstawy'])
def test_original_bad_and_reference(key):
 t=get_task(key)
 assert _evaluate(t,bad[key])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3


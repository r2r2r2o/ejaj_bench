"""test_0039_exact_report_odd_code_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task
import json
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


def test_exact_report_odd_code_real_dotnet():
    rows=json.loads((Path(__file__).parent/'f0010_f0013_exact_original.json').read_text())
    code=next(x['answer'] for x in rows if x['finding']=='F0010')
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==0


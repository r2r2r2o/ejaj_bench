"""test_0265_original_f0043_compiles_and_shows_why_stdout_alone_is_insufficient — wyodrębnione z tests/test_audit_kotlin_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench import native_ext
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0043_f0045_original.json').read_text())


pytestmark=pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc')


def test_original_f0043_compiles_and_shows_why_stdout_alone_is_insufficient():
    case=next(c for c in CASES if c['finding']=='F0043')
    result=native_ext.run_kotlin(case['answer'])
    assert result['passed'],result
    assert result['output'].splitlines()==['-1','3']


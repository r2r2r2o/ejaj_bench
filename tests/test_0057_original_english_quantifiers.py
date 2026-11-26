"""test_0057_original_english_quantifiers — wyodrębnione z tests/test_audit_en_much_many.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0205_f0268_original_answers.json').read_text())


@pytest.mark.parametrize('case',cases['F0268'],ids=lambda c:c['label'])
def test_original_english_quantifiers(case):
 score=_evaluate(get_task(case['key']),case['answer'])[0]
 assert score==(1 if 'valid' in case['label'] else 0)


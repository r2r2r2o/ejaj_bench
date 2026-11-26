"""test_0272_original_reference_prompt_and_wrong — wyodrębnione z tests/test_audit_llm_attention.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_original_reference_prompt_and_wrong():
 t=get_task('llm-uwaga')
 assert _evaluate(t,answers[t.key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3
 assert _evaluate(t,answers[t.key].replace('FlashAttention używa','FlashAttention nie używa'))[0]<2/3
 assert _evaluate(t,answers[t.key]+' Dodatkowe zdanie.')[0]<2/3


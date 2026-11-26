"""test_0276_insufficient_criteria_and_wrong_cost — wyodrębnione z tests/test_audit_llm_ft_rag.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_insufficient_criteria_and_wrong_cost():
 t=get_task('llm-fine-tune-vs-rag')
 assert _evaluate(t,'Fine-tuning do stylu, RAG do aktualnej wiedzy; RAG jest tańszy.')[0]<2/3
 assert _evaluate(t,t.solution+' Fine-tuning jest tańszy.')[0]<2/3


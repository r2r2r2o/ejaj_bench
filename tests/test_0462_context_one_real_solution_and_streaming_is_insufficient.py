"""test_0462_context_one_real_solution_and_streaming_is_insufficient — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_one_real_solution_and_streaming_is_insufficient():
    answer='Przekroczony limit 9000 > 8192. Streszcz prompt tak, aby zmieścić się w oknie; włącz też streaming.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3


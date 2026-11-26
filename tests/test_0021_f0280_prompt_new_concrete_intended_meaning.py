"""test_0021_f0280_prompt_new_concrete_intended_meaning — wyodrębnione z tests/test_audit_changed_prompts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0280_prompt_new_concrete_intended_meaning():
    t=get_task('en-h-false-friends')
    assert 'Aktualnie pracuję' in t.prompt and 'currently' in t.solution
    assert _evaluate(t,t.solution)[0]==1


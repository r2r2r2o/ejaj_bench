"""test_0020_f0249_f0287_explicit_prompts — wyodrębnione z tests/test_audit_changed_prompts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0249_f0287_explicit_prompts():
    tree=get_task('ds-drzewo-pelne')
    assert 'wszystkie poziomy są całkowicie wypełnione' in tree.prompt
    assert _evaluate(tree,'Węzły: 15')[0]==1
    t=get_task('en-collocations')
    assert 'good ___ maths' in t.prompt
    assert _evaluate(t,'1) on, 2) of, 3) at, 4) in')[0]==1
    # „good with children” jest poprawne po angielsku; nie pasuje do nowego promptu.
    assert _evaluate(t,'1) on, 2) of, 3) with, 4) in')[0]<2/3


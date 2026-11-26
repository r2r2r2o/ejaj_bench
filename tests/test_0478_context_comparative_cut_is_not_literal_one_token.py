"""test_0478_context_comparative_cut_is_not_literal_one_token — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('phrase,accepted',[
 ('1 token więcej niż 1000',True),
 ('1 token mniej niż 1000',True),
 ('1 token więcej niż 2',False),
 ('1 token mniej niż 808',False),
 ('1 token więcej niż poprzednio',True),
 ('1 token więcej niż 1 tysiąc',True),
 ('1 token mniej niż 1 tysiąc',True),
 ('1 token więcej niż 0 tysięcy',False),
])
def test_context_comparative_cut_is_not_literal_one_token(phrase,accepted):
    answer=f'Przekroczony limit 9000 > 8192. Skróć prompt o {phrase} i użyj większego okna.'
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is accepted


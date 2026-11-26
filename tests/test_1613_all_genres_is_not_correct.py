"""test_1613_all_genres_is_not_correct — wyodrębnione z tests/test_shard08_xpath_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_all_genres_is_not_correct():
 t=get_task('xml-xpath');assert _evaluate(t,'XPath: //book[year>1960]/title')[0]<1


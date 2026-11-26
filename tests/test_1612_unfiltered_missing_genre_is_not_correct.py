"""test_1612_unfiltered_missing_genre_is_not_correct — wyodrębnione z tests/test_shard08_xpath_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_unfiltered_missing_genre_is_not_correct():
 t=get_task('xml-xpath')
 a="XPath: //book[(@genre='scifi' and year>1960) or not(@genre)]/title"
 assert _evaluate(t,a)[0] < PASS_THRESHOLD


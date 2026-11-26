"""test_1614_equivalent_xpath_alternatives — wyodrębnione z tests/test_shard08_xpath_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_equivalent_xpath_alternatives():
 task=get_task('xml-xpath')
 for a in ["XPath: //book[@genre='scifi' and year>1960]/title",
           "XPath: /library/book[year > 1960][@genre = 'scifi']/title"]:
  assert _evaluate(task,a)[0]==1


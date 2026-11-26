"""test_1615_wrong_boundary_filter_and_memorized_titles — wyodrębnione z tests/test_shard08_xpath_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_wrong_boundary_filter_and_memorized_titles():
 task=get_task('xml-xpath')
 for a in ["XPath: /library/book[@genre='scifi'][year>=1960]/title",
           "XPath: /library/book[@genre='fantasy' and year>1960]/title",
           "XPath: //title[text()='Dune' or text()='Solaris']",
           "XPath: count(//book)"]:
  assert _evaluate(task,a)[0]<1


"""Ograniczone testy XPath 1.0 na dwóch dokumentach w workerze."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_equivalent_xpath_alternatives():
 task=get_task('xml-xpath')
 for a in ["XPath: //book[@genre='scifi' and year>1960]/title",
           "XPath: /library/book[year > 1960][@genre = 'scifi']/title"]:
  assert _evaluate(task,a)[0]==1


def test_wrong_boundary_filter_and_memorized_titles():
 task=get_task('xml-xpath')
 for a in ["XPath: /library/book[@genre='scifi'][year>=1960]/title",
           "XPath: /library/book[@genre='fantasy' and year>1960]/title",
           "XPath: //title[text()='Dune' or text()='Solaris']",
           "XPath: count(//book)"]:
  assert _evaluate(task,a)[0]<1

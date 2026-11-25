"""Losowe tytuły i brakujące atrybuty/rok, nie ogólna walidacja XPath."""
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task


def test_reference_on_extra_documents():
 t=get_task('xml-xpath');assert _evaluate(t,t.solution)[0]==1


def test_unfiltered_missing_genre_is_not_correct():
 t=get_task('xml-xpath')
 a="XPath: //book[(@genre='scifi' and year>1960) or not(@genre)]/title"
 assert effective_score(_evaluate(t,a)[0])==0


def test_all_genres_is_not_correct():
 t=get_task('xml-xpath');assert _evaluate(t,'XPath: //book[year>1960]/title')[0]<1

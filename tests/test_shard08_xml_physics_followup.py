"""Formy poprawne bez opcjonalnych detali i konkretne błędy treści."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score

ALT={
'xml-u-rekonstrukcja-dokumentu':'Przy prostych ścieżkach buduję trie wspólnych prefiksów, np. <a><b><c/><d/></b><e><f/></e></a>. To minimalne drzewo, ale nie odtwarza jednoznacznie oryginału: powtórzeń, wartości i kolejności nie znamy.',
'xml-u-streaming-bardzo-duzy':'Użyj SAX zdarzeń: czytaj plik strumieniowo, agregat obliczaj przyrostowo, nie wczytuj całego drzewa. Uwzględnij przestrzenie nazw, kodowanie i bezpieczne ustawienia encji oraz zmierz pamięć.',
'wiedza-u-jednostki-pochodne':'Siła to N=kg m/s², praca to J=N m, moc to W=J/s. 10 kg w g=10 m/s² podnoszę 1 m: 100 J. W 1 s średnio 100 W, w 2 s 50 W; praca ta sama, moc zależy od czasu.',
}
@pytest.mark.parametrize('key',list(ALT))
def test_valid_nonreference_answer(key):
 assert _evaluate(get_task(key),ALT[key])[0]==1

@pytest.mark.parametrize('key',list(ALT))
def test_reference(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1


def test_reordered_children_and_explicit_closing_tags():
 t=get_task('xml-u-rekonstrukcja-dokumentu')
 answer=ALT[t.key].replace('<a><b><c/><d/></b><e><f/></e></a>',
  '<a><e><f></f></e><b><d></d><c></c></b></a>')
 assert _evaluate(t,answer)[0]==1


def test_wrong_nesting_fails():
 t=get_task('xml-u-rekonstrukcja-dokumentu')
 bad=ALT[t.key].replace('<b><c/><d/></b><e><f/></e>','<b><c/><f/></b><e><d/></e>')
 assert effective_score(_evaluate(t,bad)[0])==0


def test_deep_or_oversized_xml_does_not_crash_evaluator():
 t=get_task('xml-u-rekonstrukcja-dokumentu')
 for xml in ('<a>'+'<b>'*1500+'</b>'*1500+'</a>', '<a>'+('<b/>'*13000)+'</a>'):
  score,_=_evaluate(t,xml)
  assert score<1


def test_iterparse_needs_detach_not_only_clear():
 t=get_task('xml-u-streaming-bardzo-duzy')
 bad='Użyj iterparse strumieniowo, agregat przyrostowo; nie wczytuj całego drzewa. Bierz przestrzenie nazw i kodowanie. Po rekordzie wywołaj elem.clear().'
 assert _evaluate(t,bad)[0]<1


def test_two_times_require_consistent_power():
 t=get_task('wiedza-u-jednostki-pochodne')
 bad=ALT[t.key].replace('w 2 s 50 W','w 2 s 100 W')
 assert effective_score(_evaluate(t,bad)[0])==0

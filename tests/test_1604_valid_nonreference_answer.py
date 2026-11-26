"""test_1604_valid_nonreference_answer — wyodrębnione z tests/test_shard08_xml_physics_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

ALT={
'xml-u-rekonstrukcja-dokumentu':'Przy prostych ścieżkach buduję trie wspólnych prefiksów, np. <a><b><c/><d/></b><e><f/></e></a>. To minimalne drzewo, ale nie odtwarza jednoznacznie oryginału: powtórzeń, wartości i kolejności nie znamy.',
'xml-u-streaming-bardzo-duzy':'Użyj SAX zdarzeń: czytaj plik strumieniowo, agregat obliczaj przyrostowo, nie wczytuj całego drzewa. Uwzględnij przestrzenie nazw, kodowanie i bezpieczne ustawienia encji oraz zmierz pamięć.',
'wiedza-u-jednostki-pochodne':'Siła to N=kg m/s², praca to J=N m, moc to W=J/s. 10 kg w g=10 m/s² podnoszę 1 m: 100 J. W 1 s średnio 100 W, w 2 s 50 W; praca ta sama, moc zależy od czasu.',
}


@pytest.mark.parametrize('key',list(ALT))
def test_valid_nonreference_answer(key):
 assert _evaluate(get_task(key),ALT[key])[0]==1


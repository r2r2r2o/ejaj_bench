"""B147: nota w konsoli łączy liczebność z indeksami posortowanej tabeli."""
import pytest
from localbench.report import console_summary

_MISSING=object()
def model(name,pct,grade=50,count=_MISSING,weighted=50,coverage=100):
 q={'pct':pct,'max':1,'coverage_pct':coverage,'self_grade_pct':grade,'self_grade_weighted_pct':weighted}
 if count is not _MISSING:q['self_grade_numeric_count']=count
 return {'name':name,'quality':q,'swe':{},'errors':[]}

def test_numery_wynikaja_z_rankingu_nie_kolejnosci_wejscia():
 # Model niepełny ma więcej punktów, ale spada na koniec.
 data={'models':[model('fake-low',20,count=4),model('fake-best',80,count=1),
                 model('fake-incomplete',99,count=0,coverage=10)]}
 text=console_summary(data)
 assert text.index('fake-best')<text.index('fake-low')<text.index('fake-incomplete')
 assert '#1=1; #2=4; #3=0' in text
 assert 'self_grade_error' in text and 'nie dowodzi' in text and 'nie zero' in text

@pytest.mark.parametrize('count,expected',[(_MISSING,'—'),(0,'0'),(1,'1'),(True,'—'),(-1,'—'),('1; FAKESECRET','—'),(2.5,'—'),(10**5000,'—')],
                         ids=['brak','zero','jeden','bool','minus','tekst','float','wielki'])
def test_licznik_zgodny_z_md(count,expected):
 text=console_summary({'models':[model('fake',50,count=count)]})
 assert f'#1={expected}' in text and 'FAKESECRET' not in text


def test_sama_wazona_samoocena_nie_traci_noty():
 text=console_summary({'models':[model('fake',50,grade=None,weighted=20,count=3)]})
 assert '#1=3' in text


def test_brak_samoocen_i_pusty_zbior_nie_dodaja_noty():
 assert 'Liczba wartości samooceny wg pozycji' not in console_summary({'models':[]})
 assert 'Liczba wartości samooceny wg pozycji' not in console_summary({'models':[model('fake',50,grade=None,weighted=None,count=0)]})

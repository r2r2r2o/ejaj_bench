"""B144: oddzielna tabela mówi o liczbie wartości średniej, nie o sukcesie."""
from pathlib import Path
import pytest
from localbench.report import write_markdown

_MISSING=object()

def render(tmp_path,count=_MISSING):
 q={'pct':50,'tasks':[],'self_grade_pct':100,'self_grade_weighted_pct':100,
    'self_grade_gate_ok_pct':0,'self_grade_context_cleared_pct':0,'context_isolation_ok':True}
 if count is not _MISSING:q['self_grade_numeric_count']=count
 doc={'meta':{},'models':[{'name':'FAKE-MODEL','quality':q,'swe':{},'errors':[]}]}
 return Path(write_markdown(doc,str(tmp_path/'fake.md'))).read_text()

def separate_table(md):
 heading=md.index('| Model | Średnia samoocena |')
 rows=md[heading:].splitlines()
 return rows[0],rows[2]

@pytest.mark.parametrize('count,expected',[(1,'1'),(0,'0'),(_MISSING,'—'),(True,'—'),(-1,'—'),('1 | SEKRET','—'),(1.0,'—'),(10**5000,'—')],ids=['one','zero','missing','bool','negative','string','float','enormous'])
def test_licznik_jest_bezpiecznie_wyswietlony(tmp_path,count,expected):
 md=render(tmp_path,count);header,row=separate_table(md)
 assert 'Liczba wartości' in header
 assert f'| {expected} |' in row
 assert 'SEKRET' not in md


def test_ograniczenie_jest_w_samym_raporcie(tmp_path):
 md=render(tmp_path,1).lower()
 assert 'liczba wartości' in md and 'nie dowodzi' in md and 'self_grade_error' in md

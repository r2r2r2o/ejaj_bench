"""Brak deklaracji erase to brak wiedzy, a nie dowód wpływu na ranking."""
from pathlib import Path
import pytest
from localbench.report import write_markdown


def test_brak_potwierdzenia_erase_nie_jest_nieczystoscia_ani_dowodem_porownywalnosci(tmp_path):
    d={'meta':{},'models':[{'name':'fikcyjny','quality':{
        'pct':50.0,'max':1.0,'tasks':[], 'by_category':{'wiedza':{'pct':50.0}}, 'context_isolation_ok':False,
        'context_cleared_tasks':0,'answered_tasks':1,
        'context_reset_note':'częściowe erase'},'swe':{},'errors':[]}]}
    p=Path(write_markdown(d,str(tmp_path/'raport.md')))
    text=p.read_text(encoding='utf-8')
    assert 'Izolacja kontekstu' in text
    assert 'brak potwierdzenia' in text.lower() and 'porównywalności' in text.lower()
    assert '**nieczysta**' not in text
    assert 'wyniki są porównywalne między modelami' not in text


def test_brak_kategorii_nie_ukrywa_braku_potwierdzenia(tmp_path):
    d={'meta':{},'models':[{'name':'fikcyjny','quality':{
        'pct':50.0,'tasks':[], 'context_isolation_ok':False,
        'context_cleared_tasks':0,'answered_tasks':1},'swe':{},'errors':[]}]}
    text=Path(write_markdown(d,str(tmp_path/'raport.md'))).read_text(encoding='utf-8')
    assert 'Izolacja kontekstu' in text and 'brak potwierdzenia' in text.lower()


@pytest.mark.parametrize('value',[None,0,1,'false','true',[],{}])
def test_nieznany_lub_zly_typ_flagi_nie_jest_sukcesem(tmp_path,value):
    q={'pct':50.0,'tasks':[], 'context_isolation_ok':value}
    doc={'meta':{},'models':[{'name':'fikcyjny','quality':q,'swe':{},'errors':[]}]}
    text=Path(write_markdown(doc,str(tmp_path/'unknown.md'))).read_text(encoding='utf-8')
    assert 'Izolacja kontekstu' in text and 'nieznan' in text.lower()
    assert 'niezależn' in text.lower() and 'porównywalno' in text.lower()


def test_brak_pola_to_unknown_a_brak_quality_nie_udaje_ocenianego_modelu(tmp_path):
    doc={'meta':{},'models':[{'name':'a','quality':{'pct':50,'tasks':[]},'swe':{},'errors':[]},
                             {'name':'b','quality':{},'swe':{},'errors':[]}]}
    text=Path(write_markdown(doc,str(tmp_path/'missing.md'))).read_text(encoding='utf-8')
    lines=[line for line in text.splitlines() if 'Izolacja kontekstu' in line]
    assert len(lines)==1 and '`a`' in lines[0] and 'nieznan' in lines[0].lower()


def test_true_nie_generuje_nowego_ostrzezenia(tmp_path):
    doc={'meta':{},'models':[{'name':'a','quality':{'pct':50,'tasks':[],'context_isolation_ok':True},'swe':{},'errors':[]}]}
    text=Path(write_markdown(doc,str(tmp_path/'confirmed.md'))).read_text(encoding='utf-8')
    assert 'Izolacja kontekstu' not in text

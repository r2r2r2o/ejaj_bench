"""Tymczasowe pliki, żadna zawartość nie jest analizowana ani zmieniana."""
import json,os,subprocess,sys
from pathlib import Path
import pytest
from localbench.v3.resume_path_audit import audit_resume_paths


def setup_paths(tmp_path):
    b=tmp_path/'FAKE_SECRET_base';b.write_text('not real data')
    p=tmp_path/'patch';p.write_text('fake patch')
    return b,p,tmp_path/'out',tmp_path/'report'


def test_rozne_nieistniejace_wyjscia(tmp_path):
    b,p,o,r=setup_paths(tmp_path)
    x=audit_resume_paths([b,p],o,r)
    assert x['status']=='ograniczony' and all(not v for v in x['kolizje'].values())
    assert not o.exists() and not r.exists() and b.read_text()=='not real data'


@pytest.mark.parametrize('kind',['same','symlink','hardlink'])
def test_wynik_alias_wejscia(tmp_path,kind):
    b,p,o,r=setup_paths(tmp_path)
    if kind=='same':o=b
    elif kind=='symlink':
        try:o.symlink_to(b.name)
        except (OSError,NotImplementedError):pytest.skip('symlink unavailable')
    else:
        try:os.link(b,o)
        except (OSError,NotImplementedError):pytest.skip('hardlink unavailable')
    x=audit_resume_paths([b,p],o,r)
    assert x['status']=='sygnaly' and x['kolizje']['wynik_wejscie']==1


def test_wyjscia_alias_nieistniejacy(tmp_path,symlink_or_skip):
    b,p,o,r=setup_paths(tmp_path);symlink_or_skip(r,o.name)
    x=audit_resume_paths([b,p],o,r)
    assert x['status']=='sygnaly' and x['kolizje']['wynik_raport']==1


def test_raport_alias_latki(tmp_path):
    b,p,o,r=setup_paths(tmp_path)
    x=audit_resume_paths([b,p],o,p)
    assert x['status']=='sygnaly' and x['kolizje']['raport_wejscie']==1


@pytest.mark.parametrize('case',['missing_input','missing_parent','directory_output','directory_input','too_many','bad_type'])
def test_nieobslugiwane_bez_czesciowych_sygnałów(case,tmp_path):
    b,p,o,r=setup_paths(tmp_path);ins=[b,p]
    if case=='missing_input':ins=[b,tmp_path/'missing']
    if case=='missing_parent':o=tmp_path/'missingdir'/'out'
    if case=='directory_output':o=tmp_path
    if case=='directory_input':ins=[tmp_path]
    if case=='too_many':ins=[b]*10
    if case=='bad_type':o=None
    x=audit_resume_paths(ins,o,r)
    assert x['status']=='niepelne_dane' and 'kolizje' not in x


def test_stan_moze_zmienic_sie_po_kontroli(tmp_path):
    b,p,o,r=setup_paths(tmp_path)
    assert audit_resume_paths([b,p],o,r)['status']=='ograniczony'
    try:o.symlink_to(b.name)
    except (OSError,NotImplementedError):pytest.skip('symlink unavailable')
    o.write_text('synthetic replacement')
    assert b.read_text()=='synthetic replacement'


def test_cykliczny_symlink_bez_podania_nazwy(tmp_path,symlink_or_skip):
    b,p,o,r=setup_paths(tmp_path);symlink_or_skip(o,o.name)
    x=audit_resume_paths([b,p],o,r)
    assert x['status']=='niepelne_dane' and 'FAKE_SECRET' not in json.dumps(x)


def test_brak_raportu_i_scala_kolizje(tmp_path):
    b,p,o,r=setup_paths(tmp_path)
    x=audit_resume_paths([b,p],o)
    assert x['status']=='ograniczony' and x['kolizje']['wynik_raport']==0
    y=audit_resume_paths([b,p],b,b)
    assert y['status']=='sygnaly' and y['kolizje']=={'wynik_wejscie':1,'raport_wejscie':1,'wynik_raport':1}


@pytest.mark.parametrize('suffix',['/../out','/','/.'])
def test_niekatalog_lub_specjalny_koniec_w_surowym_argumencie(tmp_path,suffix):
    b,p,o,r=setup_paths(tmp_path)
    bad=str(p)+suffix
    if suffix == '/../out' and os.path.isdir(os.path.dirname(bad)):
        # Windows może znormalizować `plik/..` jeszcze przed sprawdzeniem
        # komponentów. Wtedy wymagamy wykrycia aliasu, nie uniksowego ENOTDIR.
        x=audit_resume_paths([b,p],bad,o)
        assert x['status']=='sygnaly' and x['kolizje']['wynik_raport']==1
        return
    x=audit_resume_paths([b,p],bad,r)
    assert x['status']=='niepelne_dane' and 'kolizje' not in x
    tool=Path(__file__).resolve().parents[1]/'tools/audyt_sciezek_resume.py'
    proc=subprocess.run([sys.executable,str(tool),'--baza',str(b),'--wynik',bad],text=True,capture_output=True)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='niepelne_dane'


def test_cli_nie_wypisuje_sciezek(tmp_path):
    b,p,o,r=setup_paths(tmp_path);tool=Path(__file__).resolve().parents[1]/'tools/audyt_sciezek_resume.py'
    x=subprocess.run([sys.executable,str(tool),'--baza',str(b),'--latka',str(p),'--wynik',str(b),'--raport',str(r)],text=True,capture_output=True)
    assert x.returncode==1 and json.loads(x.stdout)['status']=='sygnaly'
    assert 'FAKE_SECRET' not in x.stdout+x.stderr

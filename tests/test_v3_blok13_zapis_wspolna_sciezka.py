"""B129: niezależne pliki tymczasowe równoczesnych zapisów, bez serwera."""
import dataclasses
import hashlib
import json
import os
from threading import Barrier, Event, Thread
import pytest
from localbench import result_store
from localbench.runspec import RunSpec, save_runspec, verify_runspec_integrity, SCHEMA_VERSION


def _specs():
    core={'schema_version':SCHEMA_VERSION,'app_version':'fake','scoring':{},'model':{},'settings':{},
          'planned_keys':['one'],'prompts':{'one':{'user':'syntetyczny'}}}
    h=hashlib.sha256(json.dumps(core,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    a=RunSpec(spec_id=h,states=('A'*1000,),schema_version=SCHEMA_VERSION,app_version='fake',
              scoring={},model={},settings={},planned_keys=('one',),prompts=core['prompts'])
    return a,dataclasses.replace(a,states=('B'*1000,))


def test_rownolegle_runspec_ten_sam_plik_nie_miesza_stanow(tmp_path,monkeypatch):
    a,b=_specs();both=Barrier(2,timeout=10);prefix=Event();whole=Event();done=Event()
    path=tmp_path/'same.json';out={};errors=[]
    def controlled_dump(d,fh,**kwargs):
        txt=json.dumps(d,**kwargs);value=d['states'][0];name=value[0]
        mid=txt.index(value)+500
        both.wait()
        if name=='A':
            fh.write(txt[:mid]);fh.flush();prefix.set()
            assert whole.wait(10)
            fh.write(txt[mid:]);fh.flush()
        else:
            assert prefix.wait(10)
            fh.write(txt);fh.flush();whole.set();assert done.wait(10)
    monkeypatch.setattr(result_store.json,'dump',controlled_dump)
    def write(name,s):
        try:out[name]=save_runspec(s,str(path))
        except BaseException as exc:errors.append(exc)
        finally:
            if name=='A':done.set()
    threads=[Thread(target=write,args=('A',a),daemon=True),Thread(target=write,args=('B',b),daemon=True)]
    for t in threads:t.start()
    for t in threads:t.join(15)
    assert not any(t.is_alive() for t in threads) and not errors
    assert out=={'A':True,'B':True}
    saved=json.loads(path.read_text(encoding='utf-8'))
    assert saved['states']==list(b.states)
    assert verify_runspec_integrity(saved)['status']=='zgodny'
    assert {x.name for x in tmp_path.iterdir()}=={'same.json'}


def test_oserror_replace_usuwa_tylko_swoj_tmp_i_zachowuje_stary_plik(tmp_path,monkeypatch):
    path=tmp_path/'old.json';path.write_text('ważna poprzednia treść',encoding='utf-8')
    monkeypatch.setattr(result_store.os,'replace',lambda *a: (_ for _ in ()).throw(OSError('fake')))
    assert result_store.zapisz_json_atomowo({'x':'y'},str(path)) is False
    assert path.read_text(encoding='utf-8')=='ważna poprzednia treść'
    assert {x.name for x in tmp_path.iterdir()}=={'old.json'}


def test_blad_serializacji_propagowany_i_tmp_usuniety(tmp_path):
    class Broken:
        def __str__(self):raise ValueError('fikcyjny')
    p=tmp_path/'x.json'
    with pytest.raises(ValueError):result_store.zapisz_json_atomowo({'x':Broken()},str(p))
    assert list(tmp_path.iterdir())==[]


def test_format_json_zachowany(tmp_path):
    d={'text':'zażółć','list':[1,True,None], 'nested':{'x':'b'}}
    p=tmp_path/'plain.json';assert result_store.zapisz_json_atomowo(d,str(p))
    assert p.read_text(encoding='utf-8')==json.dumps(d,ensure_ascii=False,indent=1,default=str)
    assert {x.name for x in tmp_path.iterdir()}=={'plain.json'}


def test_kolizja_nazwy_nie_nadpisuje_ani_nie_usuwa_cudzego_pliku(tmp_path,monkeypatch):
    from types import SimpleNamespace
    existing=tmp_path/'.localbench-powtorzenie.tmp';existing.write_text('cudze',encoding='utf-8')
    names=iter(['powtorzenie','inne'])
    monkeypatch.setattr(result_store.uuid,'uuid4',lambda:SimpleNamespace(hex=next(names)))
    p=tmp_path/'dane.json'
    assert result_store.zapisz_json_atomowo({'x':1},str(p))
    assert existing.read_text(encoding='utf-8')=='cudze' and json.loads(p.read_text())=={'x':1}
    assert {x.name for x in tmp_path.iterdir()}=={'dane.json',existing.name}


def test_wiele_kolizji_zwraca_false_bez_usuwania_cudzego(tmp_path,monkeypatch):
    from types import SimpleNamespace
    existing=tmp_path/'.localbench-powtorzenie.tmp';existing.write_text('cudze',encoding='utf-8')
    monkeypatch.setattr(result_store.uuid,'uuid4',lambda:SimpleNamespace(hex='powtorzenie'))
    assert result_store.zapisz_json_atomowo({'x':1},str(tmp_path/'dane.json')) is False
    assert existing.read_text(encoding='utf-8')=='cudze' and list(tmp_path.iterdir())==[existing]


def test_fdopen_blad_io_nie_zostawia_tmp(tmp_path,monkeypatch):
    monkeypatch.setattr(result_store.os,'fdopen',lambda *a,**kw: (_ for _ in ()).throw(OSError('fake')))
    assert result_store.zapisz_json_atomowo({'x':1},str(tmp_path/'data.json')) is False
    assert list(tmp_path.iterdir())==[]


@pytest.mark.skipif(os.name!='posix',reason='uprawnienia POSIX')
def test_prawa_odpowiadaja_zwyklemu_open_w_tym_samym_katalogu(tmp_path):
    control=tmp_path/'zwykly';control.write_text('x',encoding='utf-8')
    target=tmp_path/'wynik';assert result_store.zapisz_json_atomowo({'x':1},str(target))
    assert (target.stat().st_mode & 0o777)==(control.stat().st_mode & 0o777)

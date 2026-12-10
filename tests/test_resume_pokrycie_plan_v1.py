"""Wersjonowane pokrycie planu po resume; fikcyjne wyniki bez modeli i serwerów."""
from copy import deepcopy
import json
import subprocess
import sys

import pytest

from localbench import cli, sandbox_stamp
from localbench import quality
from proc_zegar import zegar


def rec(key, score=1.0, error=False):
    return {'key':key, 'score':score, 'error':error, 'level':1, 'domain':'fake'}


def model(name, plan, tasks, **extra):
    return {'name':name, 'quality':{'run_spec_id':'fake-id-'+name,
            'planned_keys':plan, 'tasks':tasks, **extra}}


def docs():
    base={'models':[model('A',['a1','a2','a3','a4','a5','a6'],[rec('a1'),rec('a2')]),
                    model('B',['b1','b2','b3','b4'],[rec('b1'),rec('b2',0,True)])]}
    patch={'models':[model('A',['a1','a2','a3','a4','a5','a6'],[rec('a3',0.5)]),
                     model('B',['b1','b2','b3','b4'],[rec('b2',0.25)])]}
    return base,patch


def run(tmp_path,monkeypatch,capsys,base,patch,*args, with_report=True):
    b,p,o,r=(tmp_path/x for x in ('base.json','patch.json','output.json','report.md'))
    b.write_text(json.dumps(base),encoding='utf-8');p.write_text(json.dumps(patch),encoding='utf-8')
    o.write_text('JSON_SENTINEL');r.write_text('MD_SENTINEL')
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    report_args=['--report',str(r)] if with_report else []
    rc=cli.main(['resume',str(b),str(p),'--out',str(o),*report_args,*args])
    text=capsys.readouterr().out
    return rc,o,r,text


def test_dwa_modele_licza_pokrycie_od_odrebnych_planow(tmp_path,monkeypatch,capsys):
    base,patch=docs()
    rc,out,report,text=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0 and report.exists()
    result=json.loads(out.read_text())
    a,b=(m['quality'] for m in result['models'])
    assert (a['expected_tasks'],a['planned_tasks'],a['coverage_pct'])==(6,6,50.0)
    assert (b['expected_tasks'],b['planned_tasks'],b['coverage_pct'])==(4,4,50.0)
    assert a['not_sent_tasks'] is None and b['not_sent_tasks'] is None
    for q in (a,b):
        expected=quality.summarize(q['tasks'])
        assert (q['score'],q['max'],q['pct'])==(expected['score'],expected['max'],expected['pct'])
        assert q['coverage_policy']['version']=='declared-plan-v1'
        assert q['coverage_policy']['authenticated'] is False
    assert [(r['key'],r['score']) for r in b['tasks']]==[('b1',1.0),('b2',0.25)]


def test_checkpoint_dwa_z_szesciu_zachowuje_plan_i_score(tmp_path,monkeypatch,capsys):
    plan=['a1','a2','a3','a4','a5','a6']
    checkpoint={'model':'A','run_spec_id':'fake-id-A','planned_keys':plan,
                'total':6,'tasks':[rec('a1'),rec('a2')]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,checkpoint,deepcopy(checkpoint))
    assert rc==0
    q=json.loads(out.read_text())['models'][0]['quality']
    assert (q['expected_tasks'],q['coverage_pct'],q['pct'])==(6,33.33,100.0)
    assert q['coverage_policy']['version']=='declared-plan-v1'


def test_wszystkie_zadania_i_blad_nie_liczy_sie_do_odpowiedzianych(tmp_path,monkeypatch,capsys):
    plan=['a1','a2'];base={'models':[model('A',plan,[rec('a1'),rec('a2',0,True)])]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base))
    assert rc==0
    q=json.loads(out.read_text())['models'][0]['quality']
    assert q['expected_tasks']==2 and q['answered_tasks']==1 and q['coverage_pct']==50.0
    assert q['total_tasks']==2


@pytest.mark.parametrize('problem',[
    'brak_id_baza','brak_id_latka','brak_plan_baza','brak_plan_latka',
    'plan_duplikat','plan_pusty','plan_typ','plan_inny','id_inne',
    'nazwa_duplikat','nazwa_nietekstowa','obcy_model','zadanie_poza_planem',
    'duplikat_rekordu','rekord_bez_klucza','total_sprzeczny','total_bool',
    'zadania_nie_lista','modele_pusta_latka',
])
def test_niejednoznaczne_zrodlo_odmowa_przed_zapisem(problem,tmp_path,monkeypatch,capsys):
    base,patch=docs();a=base['models'][0]['quality'];p=patch['models'][0]['quality']
    if problem=='brak_id_baza': a.pop('run_spec_id')
    elif problem=='brak_id_latka': p.pop('run_spec_id')
    elif problem=='brak_plan_baza': a.pop('planned_keys')
    elif problem=='brak_plan_latka': p.pop('planned_keys')
    elif problem=='plan_duplikat': a['planned_keys']=['a1','a1']
    elif problem=='plan_pusty': a['planned_keys']=[]
    elif problem=='plan_typ': a['planned_keys']='a1'
    elif problem=='plan_inny': p['planned_keys']=list(reversed(p['planned_keys']))
    elif problem=='id_inne': p['run_spec_id']='inny'
    elif problem=='nazwa_duplikat': base['models'][1]['name']='A'
    elif problem=='nazwa_nietekstowa': base['models'][0]['name']=1
    elif problem=='obcy_model': patch['models'][0]['name']='C'
    elif problem=='zadanie_poza_planem': p['tasks'].append(rec('obce'))
    elif problem=='duplikat_rekordu': a['tasks'].append(deepcopy(a['tasks'][0]))
    elif problem=='rekord_bez_klucza': p['tasks'].append({'score':1})
    elif problem=='total_sprzeczny': a['total']=7
    elif problem=='total_bool': a['total']=True
    elif problem=='zadania_nie_lista': p['tasks']={}
    elif problem=='modele_pusta_latka': patch['models']=[]
    rc,out,report,text=run(tmp_path,monkeypatch,capsys,base,patch,'--allow-legacy')
    assert rc==2 and 'BŁĄD' in text and 'Traceback' not in text
    assert out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


def test_latka_moze_dotyczyc_podzbioru_modeli(tmp_path,monkeypatch,capsys):
    base,patch=docs();patch['models']=patch['models'][:1]
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0
    a,b=(m['quality'] for m in json.loads(out.read_text())['models'])
    assert a['coverage_pct']==50.0 and b['coverage_pct']==25.0


def test_odmowa_rzeczywiste_cli_brak_planu(tmp_path):
    base,patch=docs();base['models'][0]['quality'].pop('planned_keys')
    a,b,out=(tmp_path/x for x in ('a.json','b.json','out.json'))
    a.write_text(json.dumps(base));b.write_text(json.dumps(patch));out.write_text('SAFE')
    proc=subprocess.run([sys.executable,'-m','localbench','resume',str(a),str(b),
                         '--out',str(out),'--allow-legacy'],capture_output=True,text=True,timeout=zegar(30))
    assert proc.returncode==2 and 'BŁĄD' in proc.stdout and 'Traceback' not in proc.stderr
    assert out.read_text()=='SAFE'


@pytest.mark.parametrize('bad', ['meta_id', 'meta_ids_typ', 'meta_ref', 'model_ref_id',
                                  'model_ref_count','total_null','ten_sam_id_inny_plan'])
def test_sprzeczne_inne_deklaracje_nie_sa_ignorowane(bad,tmp_path,monkeypatch,capsys):
    base,patch=docs()
    if bad=='meta_id': base['meta']={'run_spec_ids':['cudzy-id']}
    elif bad=='meta_ids_typ': base['meta']={'run_spec_ids':'fake-id-A'}
    elif bad=='meta_ref': base['meta']={'run_specs':[{'run_spec_id':'fake-id-A','planned_count':10}]}
    elif bad=='model_ref_id': base['models'][0]['quality']['run_spec_ref']={'run_spec_id':'inne','planned_count':6}
    elif bad=='model_ref_count': base['models'][0]['quality']['run_spec_ref']={'run_spec_id':'fake-id-A','planned_count':2}
    elif bad=='total_null': base['models'][0]['quality']['total']=None
    else: base['models'][1]['quality']['run_spec_id']='fake-id-A'
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,patch,'--allow-legacy')
    assert rc==2 and out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


def test_potwierdzone_referencje_nie_sa_uwierzytelnieniem(tmp_path,monkeypatch,capsys):
    base,patch=docs()
    for doc in (base,patch):
        for m in doc['models']:
            q=m['quality'];q['run_spec_ref']={'run_spec_id':q['run_spec_id'],'planned_count':len(q['planned_keys'])}
        doc['meta']={'run_spec_ids':['fake-id-A','fake-id-B'],
                     'run_specs':[m['quality']['run_spec_ref'] for m in doc['models']]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0
    assert all(m['quality']['coverage_policy']['authenticated'] is False for m in json.loads(out.read_text())['models'])


def test_druga_latka_niezgodna_nie_powoduje_zapisu(tmp_path,monkeypatch,capsys):
    base,good=docs();bad=deepcopy(good);bad['models'][1]['quality']['run_spec_id']='inny'
    paths=[tmp_path / x for x in ('base.json','good.json','bad.json','out.json','report.md')]
    for p,d in zip(paths[:3],(base,good,bad)):p.write_text(json.dumps(d))
    paths[3].write_text('JSON_SENTINEL');paths[4].write_text('MD_SENTINEL')
    rc=cli.main(['resume',*map(str,paths[:3]),'--out',str(paths[3]),'--report',str(paths[4])])
    assert rc==2 and paths[3].read_text()=='JSON_SENTINEL' and paths[4].read_text()=='MD_SENTINEL'


def test_duplikat_pola_json_odmowa(tmp_path):
    base,patch=docs();a,b,out=(tmp_path/x for x in ('a.json','b.json','out.json'))
    a.write_text(json.dumps(base));b.write_text('{"models": [], "models": '+json.dumps(patch['models'])+'}')
    out.write_text('SAFE')
    proc=subprocess.run([sys.executable,'-m','localbench','resume',str(a),str(b),'--out',str(out)],
                        capture_output=True,text=True,timeout=zegar(30))
    assert proc.returncode==2 and 'powtórzony klucz' in proc.stdout and out.read_text()=='SAFE'


def test_zmiana_kwalifikacji_i_wyboru_zwyciezcy_bez_zmiany_score(tmp_path,monkeypatch,capsys):
    from localbench.report import winner
    base={'models':[model('wysoki_niepelny',['a','b','c','d','e','f'],[rec('a'),rec('b')]),
                    model('nizszy_pelny',['x','y'],[rec('x',0.7),rec('y',0.7)])]}
    # Symulacja dawnego wyniku 2/2: metoda reportera wybiera wtedy pierwszy model.
    old=deepcopy(base['models'])
    for m in old:m['quality'].update(quality.summarize(m['quality']['tasks']))
    assert winner(old,'quality')['name']=='wysoki_niepelny'
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base))
    assert rc==0
    new=json.loads(out.read_text())['models']
    assert [m['quality']['pct'] for m in new]==[m['quality']['pct'] for m in old]
    assert [m['quality']['coverage_pct'] for m in new]==[33.33,100.0]
    assert winner(new,'quality')['name']=='nizszy_pelny'


def test_sse_z_poprawnym_score_nie_zmienia_reguly_licznika(tmp_path,monkeypatch,capsys):
    base={'models':[model('A',['a','b'],[{**rec('a', 0), 'channel_b_sse_error_event':True}, rec('b',0,True)])]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base),with_report=False)
    assert rc==0
    q=json.loads(out.read_text())['models'][0]['quality']
    assert q['answered_tasks']==1 and q['coverage_pct']==50.0
    assert q['tasks'][0]['channel_b_sse_error_event'] is True and q['tasks'][0]['score']==0


def test_wynik_mozna_wznowic_ponownie_z_zachowaniem_polityki(tmp_path,monkeypatch,capsys):
    base,patch=docs()
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0
    once=json.loads(out.read_text())
    next_patch={'models':[model('B',['b1','b2','b3','b4'],[rec('b3',.4)])]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,once,next_patch)
    assert rc==0
    a,b=(m['quality'] for m in json.loads(out.read_text())['models'])
    assert (a['coverage_pct'],b['coverage_pct'])==(50.0,75.0)
    assert b['expected_tasks']==4 and b['coverage_policy']['version']=='declared-plan-v1'
    assert [t['key'] for t in b['tasks']]==['b1','b2','b3']


def test_model_bez_rekordow_po_scaleniu_nie_zapisuje_wyniku(tmp_path,monkeypatch,capsys):
    base,patch=docs();base['models'][1]['quality']['tasks']=[];patch['models']=patch['models'][:1]
    rc,out,report,text=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==2 and 'nie ma żadnych rekordów' in text
    assert out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


@pytest.mark.parametrize('field', ['name','id','key'])
def test_bialy_napis_nie_jest_prawidlowa_deklaracja(field,tmp_path,monkeypatch,capsys):
    base,patch=docs()
    for doc in (base,patch):
        m=doc['models'][0];q=m['quality']
        if field=='name':m['name']=' \t'
        elif field=='id':q['run_spec_id']=' \t'
        else:q['planned_keys'][0]=' \t';q['tasks'][0]['key']=' \t'
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==2 and out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


def test_stany_wspolnych_kluczy_sa_aktualizowane_per_model(tmp_path,monkeypatch,capsys):
    plan=['x','y']
    base={'models':[model('A',plan,[rec('x',0,True)],states={'x':'pending','y':'running'}),
                    model('B',plan,[rec('x')],states={'x':'pending','y':'pending'})]}
    patch={'models':[model('A',plan,[rec('x')]),model('B',plan,[rec('x',0,True),rec('y',0,True)])]}
    rc,out,_,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0
    a,b=[m['quality'] for m in json.loads(out.read_text())['models']]
    assert a['states']=={'x':'scored','y':'running'}
    assert b['states']=={'x':'scored','y':'error'}
    assert (a['coverage_pct'],b['coverage_pct'])==(50.0,50.0)


def test_markdown_wybor_i_fallback_po_korekcie(tmp_path,monkeypatch,capsys):
    plan=['a','b','c','d','e','f']
    base={'models':[model('wysoki_niepelny',plan,[rec('a'),rec('b')]),
                    model('nizszy_pelny',['x','y'],[rec('x',.7),rec('y',.7)])]}
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base))
    assert rc==0
    md=report.read_text()
    assert '**Wskazanie opisowe jakości ogólnej:** `nizszy_pelny`' in md
    assert md.index('| 1 | **nizszy_pelny** |') < md.index('| 2 | **wysoki_niepelny** |')
    base['models'][1]['quality']['planned_keys']=['x','y','z']
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base))
    assert rc==0
    md=report.read_text()
    assert '**Wskazanie opisowe jakości ogólnej:** `wysoki_niepelny`' in md
    assert 'przy braku kandydata z pokryciem ≥90%' in md


def test_markdown_historyczny_przy_braku_score_nie_udaje_pelnego_sukcesu():
    from localbench.report import render_markdown
    tasks = [{'key':'a','error':False}]
    legacy = {'name': 'A', 'quality': quality.summarize(tasks)}
    md=render_markdown({'models': [legacy]})
    assert 'brak `score`' in md
    assert '_Wszystkie modele rozwiązały wszystkie zadania._' not in md


@pytest.mark.parametrize('raw', [None, '0.5', '1.0', 'invalid', True, -0.5, 1.5, [], {}])
def test_markdown_nieprawidlowe_lub_tekstowe_score_jawnie_oznaczone(raw):
    from localbench.report import render_markdown
    t=rec('a');t['score']=raw
    legacy = {'name': 'A', 'quality': quality.summarize([t])}
    before = deepcopy(legacy)
    md=render_markdown({'models': [legacy]})
    assert legacy == before
    assert 'score wymaga sprawdzenia' in md
    assert '_Wszystkie modele rozwiązały wszystkie zadania._' not in md


def test_markdown_zwykle_score_zachowuje_dotychczasowa_tabele(tmp_path,monkeypatch,capsys):
    base={'models':[model('A',['a','b'],[rec('a',1),rec('b',.5)])]}
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,deepcopy(base))
    assert rc==0
    md=report.read_text()
    assert 'score wymaga sprawdzenia' not in md
    assert '| A | b | 0.50 |' in md
    assert '| A | a |' not in md.split('### 4.2.',1)[1].split('## 5.',1)[0]


@pytest.mark.parametrize('raw', [float('nan'),float('inf'),float('-inf')])
def test_bezposredni_report_nie_uznaje_niefinity_score_za_sukces(raw,tmp_path):
    from localbench.report import write_markdown
    task=rec('a');q=quality.summarize([task]);task['score']=raw
    q['tasks']=[task]
    report=tmp_path/'report.md'
    write_markdown({'models':[{'name':'A','quality':q}]},str(report))
    md=report.read_text()
    assert 'score wymaga sprawdzenia' in md
    assert '_Wszystkie modele rozwiązały wszystkie zadania._' not in md


@pytest.mark.parametrize('source', ['base','patch'])
@pytest.mark.parametrize('model_index', [0,1])
@pytest.mark.parametrize('value', [10**350, -(10**350)])
def test_resume_score_integer_poza_float_odmowa_przed_zapisem(source,model_index,value,tmp_path,monkeypatch,capsys):
    base,patch=docs()
    target=(base if source=='base' else patch)['models'][model_index]['quality']['tasks'][0]
    target['score']=value
    # Również rekord zastąpiony/odrzucony przez regułę wyboru sprawdzamy na wejściu.
    rc,out,report,text=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==2 and 'score' in text and 'BŁĄD' in text
    assert out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


def test_checkpoint_z_writerow_projektu_i_wielokrotne_resume(tmp_path,monkeypatch,capsys):
    """Rzeczywisty zapis checkpointu, fikcyjne rekordy; bez modelu/serwera."""
    from types import SimpleNamespace
    from localbench.result_store import zapisz_checkpoint
    plan=['a1','a2','a3','a4','a5','a6']
    spec=SimpleNamespace(spec_id='fake-id-A',planned_keys=plan)
    base,patch,out1,out2,report=(tmp_path/x for x in ('base.json','patch.json','out1.json','out2.json','report.md'))
    b=[rec('a1'),rec('a2',0,True)];p=[rec('a2',.5),rec('a3',1)]
    assert zapisz_checkpoint(str(base),b,6,'A',1,0,'',spec=spec,
                             states={'a1':'scored','a2':'error','a3':'not_sent','a4':'not_sent','a5':'not_sent','a6':'not_sent'})
    assert zapisz_checkpoint(str(patch),p,6,'A',0,0,'',spec=spec,
                             states={'a1':'not_sent','a2':'scored','a3':'scored','a4':'not_sent','a5':'not_sent','a6':'not_sent'})
    # Ta sama pełna ścieżka CLI i rzeczywiste zapisy, bez fixture helpera run().
    monkeypatch.setattr(cli,'_odswiez_wersje_zestawu',lambda *_:None)
    monkeypatch.setattr(sandbox_stamp,'ensure_sandbox_status',lambda *_:None)
    assert cli.main(['resume',str(base),str(patch),'--out',str(out1),'--report',str(report)]) == 0
    result=json.loads(out1.read_text());q=result['models'][0]['quality']
    assert q['run_spec_id']=='fake-id-A' and q['planned_keys']==plan
    assert (q['answered_tasks'],q['expected_tasks'],q['coverage_pct'])==(3,6,50.0)
    assert [(r['key'],r['score']) for r in q['tasks']]==[('a1',1.0),('a2',.5),('a3',1.0)]
    assert (q['pct'],q['score'],q['max'])==tuple(quality.summarize(q['tasks'])[k] for k in ('pct','score','max'))
    assert q['states']['a2']=='scored' and q['states']['a3']=='scored' and q['states']['a4']=='not_sent'
    assert cli.main(['resume',str(out1),str(patch),'--out',str(out2)]) == 0
    q2=json.loads(out2.read_text())['models'][0]['quality']
    for field in ('tasks','run_spec_id','planned_keys','expected_tasks','coverage_pct','pct','score','max','states'):
        assert q2[field]==q[field]
    assert 'BŁĄD' not in capsys.readouterr().out


@pytest.mark.parametrize('raw',[float('nan'),float('inf'),float('-inf'),'NaN','1e999','-Infinity'])
@pytest.mark.parametrize('source',['base','patch'])
def test_resume_nieskonczony_score_odmowa_przed_zapisem(raw,source,tmp_path,monkeypatch,capsys):
    base,patch=docs()
    (base if source=='base' else patch)['models'][1]['quality']['tasks'][0]['score']=raw
    rc,out,report,text=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==2 and 'score' in text and 'BŁĄD' in text
    assert out.read_text()=='JSON_SENTINEL' and report.read_text()=='MD_SENTINEL'


def test_resume_odmawia_standardowego_json_liczby_1e999_przed_zapisem(tmp_path,monkeypatch,capsys):
    """JSON number może być składniowo poprawny, ale json.loads zwraca float inf."""
    plan=['a']; task=rec('a'); task['score']='SENTINEL_SCORE'
    data={'models':[model('A',plan,[task])]}
    base,patch,out=(tmp_path/x for x in ('a.json','b.json','out.json'))
    payload=json.dumps(data).replace('"SENTINEL_SCORE"','1e999')
    assert '1e999' in payload and json.loads(payload)['models'][0]['quality']['tasks'][0]['score']==float('inf')
    base.write_text(payload); patch.write_text(payload); out.write_text('SAFE')
    assert cli.main(['resume',str(base),str(patch),'--out',str(out)])==2
    text=capsys.readouterr().out
    assert 'score' in text and 'skończon' in text and out.read_text()=='SAFE'


def test_raport_resume_nie_przedstawia_historycznych_anulowan_jako_biezacych(tmp_path,monkeypatch,capsys):
    """Model B dokończony łatką; zachowane dane bazy nie dowodzą obecnych braków."""
    plan_a=['a1']; plan_b=['b1','b2']
    base={'models':[model('A',plan_a,[rec('a1')]),
                    model('B',plan_b,[rec('b1')], aborted_tasks=1, aborted_keys=['b2'])]}
    patch={'models':[model('B',plan_b,[rec('b2')])]}
    rc,out,report,_=run(tmp_path,monkeypatch,capsys,base,patch)
    assert rc==0
    q=json.loads(out.read_text())['models'][1]['quality']
    assert q['coverage_pct']==100 and q['answered_tasks']==2 and q['not_sent_tasks'] is None
    assert q['score']==quality.summarize(q['tasks'])['score']
    assert q['aborted_tasks']==1 and q['aborted_keys']==['b2']  # zachowane, nie bieżące braki
    md=report.read_text()
    assert '**Historyczne pola przerwania:**' in md
    assert 'nie ustalają liczby niewysłanych zadań po scaleniu' in md
    assert '**Przerwano przed wysłaniem:** `B`' not in md

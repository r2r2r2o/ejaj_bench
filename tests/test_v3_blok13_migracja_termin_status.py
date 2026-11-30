"""Zachowanie historycznego terminu, wyłącznie fikcyjne pliki i zegar."""
import json
from types import SimpleNamespace

import pytest
from tools import v3_migracja as mig


@pytest.fixture
def fake(tmp_path, monkeypatch):
    root = tmp_path / 'repo'; root.mkdir()
    task = root / 'task.py'; task.write_text('Task(key="x")\n')
    operator = tmp_path / 'operator'; operator.mkdir()
    state, queue, ms = operator / 'stan.json', operator / 'kolejka.json', operator / 'ms.json'
    queue.write_text(json.dumps({'paths':['task.py']}))
    for name, value in [('ROOT',root),('STAN',state),('KOLEJKA',queue),('MIGRATION_STATE',ms)]:
        monkeypatch.setattr(mig,name,value)
    monkeypatch.setattr(mig,'_moduly',lambda:[task])
    monkeypatch.setattr(mig,'_spec_po_key',lambda:{'x':SimpleNamespace(source_path='task.py')})
    monkeypatch.setattr(mig,'_blok',lambda s:mig.BEGIN+'\n# key=x\n'+mig.END+'\n')
    monkeypatch.setattr(mig.time,'time',lambda:100000.0)
    return task,state,queue,ms


@pytest.mark.parametrize('dry', [False, True])
@pytest.mark.parametrize('hard,expected', [(99999,102700),(100000,102700),(100123,100123),(103000,102700)])
def test_deadline_status_operatora_nie_sa_warunkiem_startu(fake, hard, expected, dry, capsys):
    task,state,_,ms=fake
    state.write_text(json.dumps({'kolejka':{'cursor':0},'status':'czeka_na_kontynuuj','blok_deadline_epoch':hard}))
    before=task.read_text()
    mig.run_block(dry_run=dry)
    outcome=json.loads(capsys.readouterr().out)
    assert outcome['deadline_epoch']==expected and outcome['cursor']==1
    if dry:
        assert task.read_text()==before and not ms.exists()
    else:
        assert task.read_text()!=before and ms.is_file()
        assert json.loads(state.read_text())['status']=='czeka_na_kontynuuj'


def test_uplyw_terminu_w_trakcie_pliku_nie_przerywa_zapisu(fake, monkeypatch, capsys):
    task, state, queue, ms = fake
    second = task.parent / 'second.py'; second.write_text('Task(key="y")\n')
    queue.write_text(json.dumps({'paths':['task.py','second.py']}))
    state.write_text(json.dumps({'kolejka':{'cursor':0},'status':'w_toku','blok_deadline_epoch':100001}))
    monkeypatch.setattr(mig,'_moduly',lambda:[task,second])
    monkeypatch.setattr(mig,'_spec_po_key',lambda:{'x':SimpleNamespace(source_path='task.py'),'y':SimpleNamespace(source_path='second.py')})
    clock = [100000.0]
    monkeypatch.setattr(mig.time,'time',lambda:clock[0])
    def block(_spec):
        # Symulujemy tylko upływ zegara przy budowie pierwszego bloku.
        clock[0] = 100002.0
        return mig.BEGIN + '\n# fake\n' + mig.END + '\n'
    monkeypatch.setattr(mig,'_blok',block)
    second_before=second.read_bytes()
    mig.run_block()
    outcome=json.loads(capsys.readouterr().out)
    assert task.read_text().startswith(mig.BEGIN) and second.read_bytes()==second_before
    assert outcome['cursor']==1 and outcome['status']=='zatrzymano_deadline' and ms.exists()
    assert json.loads(state.read_text())['kolejka']['cursor']==1

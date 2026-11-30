"""Sterownik jest testowany wyłącznie na fikcyjnym katalogu i stanie."""
import json
from types import SimpleNamespace

import pytest
from tools import v3_migracja as mig


@pytest.fixture
def fake(monkeypatch, tmp_path):
    root = tmp_path / 'repo'
    root.mkdir()
    data = tmp_path / 'operator'
    data.mkdir()
    state = data / 'stan.json'
    queue = data / 'kolejka.json'
    migration = data / 'migration_state.json'
    state.write_text(json.dumps({'kolejka': {'cursor': 0}, 'blok': 13, 'status': 'w_toku'}))
    queue.write_text(json.dumps({'paths': ['task.py']}))
    task = root / 'task.py'
    monkeypatch.setattr(mig, 'ROOT', root)
    monkeypatch.setattr(mig, 'STAN', state)
    monkeypatch.setattr(mig, 'KOLEJKA', queue)
    monkeypatch.setattr(mig, 'MIGRATION_STATE', migration)
    monkeypatch.setattr(mig, '_moduly', lambda: [task])
    monkeypatch.setattr(mig, '_spec_po_key', lambda: {'real': SimpleNamespace(source_path='task.py')})
    monkeypatch.setattr(mig, '_blok', lambda s: mig.BEGIN + '\n# key=real\n' + mig.END + '\n')
    return task, state, queue, migration


@pytest.mark.parametrize('body', [
    'Task(key="real")\nTask(key="inny")\n',
    'Task(key="real")\nTask(key=dynamiczny)\n',
    'Task(key=123)\n', 'Task(key=True)\n', 'Task(key=None)\n',
    'Task(key="")\n', 'Task(key=dynamiczny)\n', 'Task()\n',
])
def test_niejednoznaczny_lub_niejawny_klucz_jest_odrzucany(tmp_path, body):
    path = tmp_path / 'task.py'
    path.write_text(body)
    assert mig._key_z_pliku(path) == ''


def test_jeden_doslowny_klucz_jest_znajdowany(tmp_path):
    path = tmp_path / 'task.py'
    path.write_text('Task(key="real")\n')
    assert mig._key_z_pliku(path) == 'real'


@pytest.mark.parametrize('dry_run', [False, True])
def test_nieznany_klucz_nie_dobiera_pierwszego_speca(fake, dry_run):
    task, state, queue, migration = fake
    task.write_text('Task(key="obcy")\n')
    before_task, before_state, before_queue = task.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises(RuntimeError, match='brak TaskSpec'):
        mig.run_block(dry_run=dry_run)
    assert (task.read_bytes(), state.read_bytes(), queue.read_bytes()) == (before_task, before_state, before_queue)
    assert not migration.exists()


@pytest.mark.parametrize('dry_run', [False, True])
def test_niezgodna_sciezka_speca_nie_jest_migrowana(fake, monkeypatch, dry_run):
    task, state, queue, migration = fake
    task.write_text('Task(key="real")\n')
    monkeypatch.setattr(mig, '_spec_po_key', lambda: {'real': SimpleNamespace(source_path='inne.py')})
    original = task.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises(RuntimeError, match='sciezka TaskSpec'):
        mig.run_block(dry_run=dry_run)
    assert (task.read_bytes(), state.read_bytes(), queue.read_bytes()) == original
    assert not migration.exists()


@pytest.mark.parametrize('dry_run', [False, True])
@pytest.mark.parametrize('markers', [
    mig.BEGIN, mig.END,
    mig.END + '\n' + mig.BEGIN,
    mig.BEGIN + '\n' + mig.BEGIN + '\n' + mig.END,
    mig.BEGIN + '\n' + mig.END + '\n' + mig.END,
    mig.BEGIN + '\n' + mig.END + '\n' + mig.BEGIN + '\n' + mig.END,
])
def test_uszkodzone_znaczniki_nie_modyfikuja_pliku(fake, markers, dry_run):
    task, state, queue, migration = fake
    task.write_text(markers + '\nTask(key="real")\n')
    before_task, before_state, before_queue = task.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises(RuntimeError, match='znacznik'):
        mig.run_block(dry_run=dry_run)
    assert (task.read_bytes(), state.read_bytes(), queue.read_bytes()) == (before_task, before_state, before_queue)
    assert not migration.exists()


@pytest.mark.parametrize('dry_run', [False, True])
@pytest.mark.parametrize('container', ['triple_string', 'inline_comments', 'long_comments'])
def test_teksty_znacznikow_nie_sa_poprawnymi_naglowkami(fake, container, dry_run):
    task, state, queue, migration = fake
    if container == 'triple_string':
        text = 'DANE = """\n' + mig.BEGIN + '\n' + mig.END + '\n"""\n'
    elif container == 'inline_comments':
        text = 'x = 1  ' + mig.BEGIN + '\ny = 2  ' + mig.END + '\n'
    else:
        text = '# opis ' + mig.BEGIN + '\n# opis ' + mig.END + '\n'
    task.write_text(text + 'Task(key="real")\n')
    before = task.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises(RuntimeError, match='znacznik'):
        mig.run_block(dry_run=dry_run)
    assert (task.read_bytes(), state.read_bytes(), queue.read_bytes()) == before
    assert not migration.exists()


def test_blad_drugiego_pliku_nie_cofa_pierwszego(fake, monkeypatch):
    task, state, queue, migration = fake
    task.write_text('Task(key="real")\n')
    second = task.parent / 'second.py'
    second.write_text('Task(key="obcy")\n')
    queue.write_text(json.dumps({'paths': ['task.py', 'second.py']}))
    monkeypatch.setattr(mig, '_moduly', lambda: [task, second])
    state_before, second_before = state.read_bytes(), second.read_bytes()
    with pytest.raises(RuntimeError, match='brak TaskSpec'):
        mig.run_block()
    assert task.read_text().startswith(mig.BEGIN)
    assert second.read_bytes() == second_before
    assert state.read_bytes() == state_before and not migration.exists()


@pytest.mark.parametrize('existing', [False, True])
def test_jednoznaczna_migracja_tylko_fake(fake, existing):
    task, state, _, migration = fake
    old = (mig.BEGIN + '\n# old\n' + mig.END + '\n') if existing else ''
    task.write_text(old + 'Task(key="real")\n')
    mig.run_block()
    assert task.read_text() == mig.BEGIN + '\n# key=real\n' + mig.END + '\nTask(key="real")\n'
    assert json.loads(state.read_text())['kolejka']['cursor'] == 1
    assert json.loads(migration.read_text())['status'] == 'zakonczona'

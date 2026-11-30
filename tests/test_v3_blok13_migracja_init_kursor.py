"""Bezpečné izolované testy init: žádné skutečné soubory operátora."""
import json
from pathlib import Path
import pytest
from tools import v3_migracja as mig


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    root = tmp_path / 'repo'
    root.mkdir()
    task = root / 'task.py'
    task.write_text('Task(key="a")\n')
    folder = tmp_path / 'operator'
    folder.mkdir()
    state, queue = folder / 'stan.json', folder / 'kolejka.json'
    monkeypatch.setattr(mig, 'ROOT', root)
    monkeypatch.setattr(mig, 'STAN', state)
    monkeypatch.setattr(mig, 'KOLEJKA', queue)
    monkeypatch.setattr(mig, '_moduly', lambda: [task])
    return state, queue


def write_state(p, cursor):
    p.write_text(json.dumps({'kolejka': {'cursor': cursor, 'task_files_total': 1}, 'status': 'w_toku'}))


@pytest.mark.parametrize('old', [None, 'broken', ['inny.py'], ['task.py', 'inny.py']])
def test_init_nie_przypisuje_cursora_innej_kolejce(isolated, old):
    state, queue = isolated
    write_state(state, 1)
    if old == 'broken': queue.write_text('{')
    elif old is not None: queue.write_text(json.dumps({'paths': old}))
    previous_state = state.read_bytes()
    previous_queue = queue.read_bytes() if queue.exists() else None
    with pytest.raises((RuntimeError, ValueError)):
        mig.init()
    assert state.read_bytes() == previous_state
    assert (queue.read_bytes() if queue.exists() else None) == previous_queue


@pytest.mark.parametrize('cursor', [-1, 2, True, None])
def test_init_odrzuca_niepoprawny_cursor(isolated, cursor):
    state, queue = isolated
    write_state(state, cursor)
    queue.write_text(json.dumps({'paths': ['task.py']}))
    old = state.read_bytes(), queue.read_bytes()
    with pytest.raises((RuntimeError, ValueError)):
        mig.init()
    assert (state.read_bytes(), queue.read_bytes()) == old


def test_init_nie_nadpisuje_kolejki_przy_uszkodzonym_stanie(isolated):
    state, queue = isolated
    state.write_text('{')
    queue.write_text(json.dumps({'paths': ['stara.py']}))
    old = state.read_bytes(), queue.read_bytes()
    with pytest.raises(ValueError): mig.init()
    assert (state.read_bytes(), queue.read_bytes()) == old


def test_init_blad_zapisu_stanu_nie_cofa_zapisu_kolejki(isolated, monkeypatch):
    state, queue = isolated
    write_state(state, 0)
    queue.write_text(json.dumps({'paths': ['stara.py']}))
    old_state, old_queue = state.read_bytes(), queue.read_bytes()
    real_write = Path.write_text
    def controlled_write(path, *args, **kwargs):
        if path == state:
            raise OSError('synthetic failure')
        return real_write(path, *args, **kwargs)
    monkeypatch.setattr(Path, 'write_text', controlled_write)
    with pytest.raises(OSError, match='synthetic failure'):
        mig.init()
    assert state.read_bytes() == old_state
    assert queue.read_bytes() != old_queue
    assert json.loads(queue.read_text())['paths'] == ['task.py']


@pytest.mark.parametrize('cursor,old_paths', [(0, None), (0, ['stara.py']), (1, ['task.py'])])
def test_init_poprawna_kolejka_i_cursor(isolated, cursor, old_paths):
    state, queue = isolated
    write_state(state, cursor)
    if old_paths is not None: queue.write_text(json.dumps({'paths': old_paths}))
    mig.init()
    assert json.loads(queue.read_text())['paths'] == ['task.py']
    parsed = json.loads(state.read_text())
    assert parsed['kolejka']['cursor'] == cursor and parsed['kolejka']['task_files_total'] == 1
    assert parsed['status'] == 'w_toku'

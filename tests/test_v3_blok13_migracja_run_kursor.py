"""Walidacja kursora/kolejki w fikcyjnej kolejce i kopiach plików."""
import json
from types import SimpleNamespace

import pytest
from tools import v3_migracja as mig


@pytest.fixture
def fake(tmp_path, monkeypatch):
    root = tmp_path / 'repo'; root.mkdir()
    task = root / 'task.py'; task.write_text('Task(key="real")\n')
    operator = tmp_path / 'operator'; operator.mkdir()
    state, queue, ms = operator / 'stan.json', operator / 'kolejka.json', operator / 'ms.json'
    monkeypatch.setattr(mig, 'ROOT', root)
    monkeypatch.setattr(mig, 'STAN', state)
    monkeypatch.setattr(mig, 'KOLEJKA', queue)
    monkeypatch.setattr(mig, 'MIGRATION_STATE', ms)
    monkeypatch.setattr(mig, '_moduly', lambda: [task])
    monkeypatch.setattr(mig, '_spec_po_key', lambda: {'real': SimpleNamespace(source_path='task.py')})
    monkeypatch.setattr(mig, '_blok', lambda s: mig.BEGIN + '\n# key=real\n' + mig.END + '\n')
    return task, state, queue, ms


def exercise(fake, cursor, paths, dry):
    task, state, queue, ms = fake
    state.write_text(json.dumps({'kolejka': {'cursor': cursor}, 'status': 'w_toku'}))
    queue.write_text(json.dumps({'paths': paths}))
    before = task.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises((RuntimeError, ValueError), match='cursor|kolejka|sciezk'):
        mig.run_block(dry_run=dry)
    assert (task.read_bytes(), state.read_bytes(), queue.read_bytes()) == before
    assert not ms.exists()


@pytest.mark.parametrize('dry', [False, True])
@pytest.mark.parametrize('cursor', [-1, 2, True, False, None, '1', 0.5])
def test_niepoprawny_cursor_bez_zapisu(fake, cursor, dry):
    exercise(fake, cursor, ['task.py'], dry)


@pytest.mark.parametrize('dry', [False, True])
@pytest.mark.parametrize('paths', [
    None, 'task.py', ['task.py', 42], ['task.py', ''],
    ['task.py', 'task.py'], ['task.py', './task.py'],
    ['task.py', '../poza.py'], ['task.py', 'pod/../poza.py'],
    ['task.py', '<ABSOLUTE>'], ['task.py', 'bad\u0000name'],
])
def test_niepoprawna_kolejka_bez_zapisu(fake, paths, dry):
    if isinstance(paths, list) and '<ABSOLUTE>' in paths:
        # Ścieżka absolutna nadal wskazuje tylko na fikcyjny katalog testowy.
        outside = fake[0].parent.parent / 'outside.py'
        outside.write_text('Task(key="inny")\n')
        paths = [str(outside) if p == '<ABSOLUTE>' else p for p in paths]
    exercise(fake, 0, paths, dry)


def test_pusta_lista_i_zerowy_cursor_nie_dowodza_kompletnosci(fake, monkeypatch):
    task, state, queue, _ = fake
    original = task.read_bytes()
    state.write_text(json.dumps({'kolejka': {'cursor': 0}, 'status': 'w_toku'}))
    queue.write_text(json.dumps({'paths': []}))
    monkeypatch.setattr(mig, '_moduly', lambda: [])
    mig.run_block(dry_run=True)
    assert task.read_bytes() == original


@pytest.mark.parametrize('dry', [False, True])
@pytest.mark.parametrize('paths,cursor', [
    (['task.py'], 0),
    (['task.py', 'stary.py'], 1),
    (['second.py', 'task.py'], 1),
])
def test_niezgodna_z_rejestrem_kolejka_zatrzymuje_przed_zapisem(fake, monkeypatch, paths, cursor, dry):
    task, state, queue, ms = fake
    second = task.parent / 'second.py'
    second.write_text('Task(key="inny")\n')
    monkeypatch.setattr(mig, '_moduly', lambda: [task, second])
    state.write_text(json.dumps({'kolejka': {'cursor': cursor}, 'status': 'w_toku'}))
    queue.write_text(json.dumps({'paths': paths}))
    before = task.read_bytes(), second.read_bytes(), state.read_bytes(), queue.read_bytes()
    with pytest.raises(RuntimeError, match='kolejk'):
        mig.run_block(dry_run=dry)
    assert (task.read_bytes(), second.read_bytes(), state.read_bytes(), queue.read_bytes()) == before
    assert not ms.exists()

"""Concurrent production grading keeps each request's state private."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import sys
import threading
import time
from types import SimpleNamespace

import pytest

from localbench import quality, sandbox
from localbench.client import LLMClient, LLMResponse
from localbench.config import ModelConfig, Settings
from localbench.tasks import all_tasks, get_task


@pytest.mark.toolchain
def test_rpc_fixtures_do_not_change_host_state_while_grading(tmp_path):
    if sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated worker')
    import sqlite3

    host = Path.cwd(), sys.stdout, sys.stderr, sqlite3
    ready = tmp_path / 'ready'
    release = tmp_path / 'release'
    test_code = f'''
from pathlib import Path
import time
from solucja import answer
assert Path('fixture.txt').read_text() == 'A'
Path({str(ready)!r}).touch()
deadline = time.monotonic() + 10
while not Path({str(release)!r}).exists() and time.monotonic() < deadline:
    time.sleep(.01)
assert Path({str(release)!r}).exists()
assert Path('fixture.txt').read_text() == answer()
'''
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(sandbox.run_python_sandboxed, 'def answer(): return "A"',
                             test_code, {'fixture.txt': 'A'}, 25)
        try:
            deadline = time.monotonic() + 12
            while not ready.exists() and not future.done() and time.monotonic() < deadline:
                time.sleep(.01)
            assert ready.exists(), future.result(timeout=14)
            during = Path.cwd(), sys.stdout, sys.stderr, sys.modules.get('sqlite3')
        finally:
            release.touch()
        result = future.result(timeout=25)
    assert result['passed'], result['output']
    assert during == host


@pytest.mark.toolchain
@pytest.mark.xdist_group('isolated_grader_thread_pressure')
def test_quality_parallel_grades_mixed_routes_and_preserves_order(monkeypatch, tmp_path):
    if sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated worker')
    from localbench.v3.reference import reference_solution

    monkeypatch.setenv('LOCALBENCH_V3', '0')
    keys = ['kod-json-flatten', 'linux-potok', 'sqlite-podstawy', 'mat-rownanie', 'basic-planety',
            'kod-statystyki', 'dane-sql-join', 'kod-fizzbuzz', 'kod-bisekcja']
    answers = {}
    synchronized = set()
    for key in keys:
        task = get_task(key)
        assert task is not None
        answer = reference_solution(task)
        assert answer
        prompt = quality.build_user_prompt(task)
        answers[prompt] = answer
        if key in {'mat-rownanie', 'basic-planety'}:
            synchronized.add(prompt)
    # A missing toolchain must fail its own assertion, not strand unrelated
    # HTTP stubs at a barrier that includes a preflight-skipped task.
    gate = threading.Barrier(2)

    def chat(_model, messages, **kwargs):
        prompt = messages[-1]['content']
        if prompt in synchronized:
            gate.wait(15)
        return LLMResponse(answers[prompt])

    keys_set = set(keys)
    expected_order = [task.key for task in all_tasks() if task.key in keys_set]
    checkpoint = tmp_path / 'parallel.json'
    client = LLMClient('http://127.0.0.1:1')
    monkeypatch.setattr(client, 'chat', chat)
    out = quality.run_quality(client, ModelConfig(name='test'), Settings(),
                              keys=keys, concurrency=8, shuffle=False, progress=False,
                              checkpoint_path=str(checkpoint))
    assert out['planned_keys'] == expected_order
    assert [row['key'] for row in out['tasks']] == expected_order
    failures = [(row['key'], row['score'], row['detail']) for row in out['tasks'] if row['score'] != 1]
    assert not failures, '\n'.join(f'{key}: {score}: {detail}' for key, score, detail in failures)
    assert out['states'] == dict.fromkeys(keys, 'scored')
    saved = json.loads(checkpoint.read_text(encoding='utf-8'))
    assert saved['states'] == out['states']
    assert {row['key'] for row in saved['tasks']} == keys_set
    assert len(saved['tasks']) == len(keys)


@pytest.mark.toolchain
def test_worker_slots_are_shared_across_processes_and_released(tmp_path):
    if sys.platform != 'linux' or sandbox.exec_policy()['mode'] != 'isolated':
        pytest.skip('requires isolated Linux worker')
    from localbench.isolated_worker import terminate, worker_slots

    # Pula jest suwakiem (LOCALBENCH_WORKER_SLOTS), wiec „pelno" znaczy
    # „zajete wszystkie N", a nie „jeden trzeci". Wczesniejsza wersja tego testu
    # trzymala JEDNEGO robota i oczekiwala odmowy — przy N > 1 byloby to zielne
    # klamstwo albo czerwiens bez winy kodu, w zaleznosci od srodowiska.
    try:
        slots = worker_slots()
    except Exception as exc:                       # nieprawidlowy suwak => nie badamy dalej
        pytest.skip(f'LOCALBENCH_WORKER_SLOTS odrzucony: {exc}')

    cmd = [sys.executable, '-I', '-c', 'input()']
    check_slot = '''
from localbench.isolated_worker import _reserve_slot, WorkerUnavailable
import os
try:
    fd = _reserve_slot(0)
except WorkerUnavailable as exc:
    if 'brak wolnego slotu' not in str(exc):
        raise
    print('full')
else:
    os.close(fd)
    print('available')
'''
    cwd = tmp_path / 'held'
    cwd.mkdir()
    trzymane = []
    try:
        for _ in range(slots):
            trzymane.append(sandbox.worker_spawn(cmd, cwd=cwd, stdin=subprocess.PIPE))
        result = subprocess.run([sys.executable, '-B', '-c', check_slot], text=True,
                                check=True, capture_output=True, timeout=10)
        assert result.stdout.strip() == 'full', (
            f'zajete {slots} z {slots} slotow, a wiec wniosek o nastepny musi byc „full"; '
            'dostal „available" — pula nie dziala lub liczba robotow nie zgadza sie z suwakiem')
    finally:
        for proc in trzymane:
            terminate(proc)
            proc.wait(timeout=10)
            if proc.stdin is not None:
                proc.stdin.close()
    # This request must still complete after the previous launcher was reaped.
    result = sandbox.worker_run([sys.executable, '-I', '-c', 'print(42)'], cwd=tmp_path,
                                timeout=5)
    assert result.returncode == 0 and result.stdout == '42\n'


def test_parallel_interrupt_does_not_dispatch_queued_tasks(monkeypatch, tmp_path):
    tasks = [task for task in all_tasks() if task.key.startswith('basic-')][:6]
    assert len(tasks) == 6
    both_started = threading.Barrier(2)
    finishing = threading.Event()
    started = []
    started_lock = threading.Lock()

    def run_one(_client, _model, _settings, task, **kwargs):
        with started_lock:
            started.append(task.key)
        if task.key == tasks[0].key:
            both_started.wait(5)
            raise KeyboardInterrupt()
        if task.key == tasks[1].key:
            both_started.wait(5)
            finishing.wait(.2)
        return {'key': task.key, 'score': 1.0, 'detail': 'ok'}

    monkeypatch.setattr(quality, '_run_one_task', run_one)
    monkeypatch.setattr('localbench.grader_preflight.unavailable_tasks', lambda *a, **k: {})
    checkpoint = tmp_path / 'quality.json'
    keys = [task.key for task in tasks]
    with pytest.raises(KeyboardInterrupt):
        quality.run_quality(LLMClient('http://127.0.0.1:1'), ModelConfig(name='test'), Settings(), keys=keys,
                            checkpoint_path=str(checkpoint), concurrency=2, shuffle=False,
                            progress=False)
    saved = json.loads(checkpoint.read_text(encoding='utf-8'))
    assert set(started) == set(keys[:2])
    assert all(saved['states'][key] == 'pending' for key in keys[2:])
    assert saved['states'][keys[1]] == 'scored'
    assert [row['key'] for row in saved['tasks']] == [keys[1]]


@pytest.mark.parametrize('before_future_return', [True, False])
def test_parallel_interrupt_between_submission_and_registration(
        monkeypatch, tmp_path, before_future_return):
    from localbench import scheduling

    class InterruptedPool(ThreadPoolExecutor):
        def submit(self, fn, /, *args, **kwargs):
            super().submit(fn, *args, **kwargs)
            raise KeyboardInterrupt()

    class InterruptedStates(dict):
        def __setitem__(self, key, value):
            super().__setitem__(key, value)
            if value == 'running':
                raise KeyboardInterrupt()

    started = []

    def run_one(_client, _model, _settings, task, **kwargs):
        started.append(task.key)
        return {'key': task.key, 'score': 1.0, 'detail': 'ok'}

    if before_future_return:
        monkeypatch.setattr(scheduling, 'ThreadPoolExecutor', InterruptedPool)
    else:
        prepare = scheduling.przygotuj_plan

        def interrupted_plan(**kwargs):
            plan = prepare(**kwargs)
            plan.states = InterruptedStates(plan.states)
            return plan

        monkeypatch.setattr(scheduling, 'przygotuj_plan', interrupted_plan)
    monkeypatch.setattr(quality, '_run_one_task', run_one)
    keys = ['basic-planety', 'basic-stolica-francji']
    checkpoint = tmp_path / 'parallel.json'
    with pytest.raises(KeyboardInterrupt):
        quality.run_quality(LLMClient('http://127.0.0.1:1'), ModelConfig(name='test'), Settings(),
                            keys=keys, concurrency=2, progress=False, shuffle=False,
                            checkpoint_path=str(checkpoint))
    saved = json.loads(checkpoint.read_text(encoding='utf-8'))
    assert not started
    assert saved['states'] == dict.fromkeys(keys, 'pending')
    assert not saved['tasks']


def test_isolation_test_override_is_scoped_to_its_thread():
    both_active = threading.Barrier(2)
    both_observed = threading.Barrier(2)
    with ThreadPoolExecutor(max_workers=1) as pool:
        def other_probe():
            with sandbox.bez_izolacji('drugie wywołanie'):
                both_active.wait(5)
                reason = sandbox.host_isolation()['reason']
                both_observed.wait(5)
                return reason

        with sandbox.bez_izolacji('pierwsze wywołanie'):
            other = pool.submit(other_probe)
            both_active.wait(5)
            own_reason = sandbox.host_isolation()['reason']
            both_observed.wait(5)
        assert other.result(timeout=5) == 'drugie wywołanie'
    assert own_reason == 'pierwsze wywołanie'


def test_parallel_error_threshold_keeps_pending_keys(monkeypatch, tmp_path):
    keys = [task.key for task in all_tasks() if task.key.startswith('basic-')][:10]
    assert len(keys) == 10

    def run_one(_client, _model, _settings, task, **kwargs):
        return {'key': task.key, 'score': 0.0, 'detail': 'server down',
                'error': True, '_infra': 'llm'}

    monkeypatch.setattr(quality, '_run_one_task', run_one)
    checkpoint = tmp_path / 'model-errors.json'
    out = quality.run_quality(LLMClient('http://127.0.0.1:1'), ModelConfig(name='test'),
                              Settings(continue_on_errors=False), keys=keys, concurrency=2,
                              progress=False, shuffle=False, checkpoint_path=str(checkpoint))
    assert 6 <= out['model_errors'] <= 7
    pending = [key for key, state in out['states'].items() if state == 'pending']
    assert pending == keys[out['model_errors']:]
    assert out['aborted_keys'] == pending
    saved = json.loads(checkpoint.read_text(encoding='utf-8'))
    assert saved['partial_abort']
    assert saved['states'] == out['states']


@pytest.mark.parametrize('before_record', [True, False])
def test_parallel_interrupt_during_collection_saves_each_completed_record_once(
        monkeypatch, tmp_path, before_record):
    keys = [task.key for task in all_tasks() if task.key.startswith('basic-')][:2]
    from localbench import plan

    both_started = threading.Barrier(2)

    def run_one(_client, _model, _settings, task, **kwargs):
        both_started.wait(5)
        return {'key': task.key, 'score': 0.0, 'detail': 'server down',
                'error': True, '_infra': 'llm'}

    real_update = plan.EtaModel.update
    real_save = quality._zapisz_checkpoint
    interrupted = False

    def interrupt():
        nonlocal interrupted
        if not interrupted:
            interrupted = True
            raise KeyboardInterrupt()

    def update(*args, **kwargs):
        if before_record:
            interrupt()
        return real_update(*args, **kwargs)

    def save(*args, **kwargs):
        if not before_record:
            interrupt()
        return real_save(*args, **kwargs)

    monkeypatch.setattr(quality, '_run_one_task', run_one)
    monkeypatch.setattr(plan.EtaModel, 'update', update)
    monkeypatch.setattr(quality, '_zapisz_checkpoint', save)
    checkpoint = tmp_path / 'interrupted.json'
    with pytest.raises(KeyboardInterrupt):
        quality.run_quality(LLMClient('http://127.0.0.1:1'), ModelConfig(name='test'), Settings(),
                            keys=keys, concurrency=2, shuffle=False, progress=False,
                            checkpoint_path=str(checkpoint))
    saved = json.loads(checkpoint.read_text(encoding='utf-8'))
    assert sorted(row['key'] for row in saved['tasks']) == sorted(keys)
    assert saved['model_errors'] == len(keys)
    assert saved['states'] == dict.fromkeys(keys, 'error')


def test_rpc_controller_write_obeys_deadline(monkeypatch, tmp_path):
    from localbench import rpc_grader

    spawn = subprocess.Popen
    processes = []

    def controller(_cmd, **kwargs):
        # A trusted test double never reads stdin. It exits on its own so
        # the regression fails promptly even with the old blocking writer.
        proc = spawn([sys.executable, '-I', '-c', 'import time; time.sleep(3)'], **kwargs)
        processes.append(proc)
        return proc

    monkeypatch.setattr(rpc_grader.subprocess, 'Popen', controller)
    begin = time.monotonic()
    session = SimpleNamespace(deadline=begin + .5)
    with pytest.raises(rpc_grader._GraderProcessError, match='TIMEOUT'):
        rpc_grader._grade_in_controller('assert True', session, {'fixture.txt': 'a' * 262144}, tmp_path)
    assert time.monotonic() - begin < 3
    assert processes and processes[0].poll() is not None


def test_rpc_reaps_worker_when_interrupted_before_hello(monkeypatch):
    from localbench import isolated_worker, rpc_grader

    class InterruptedQueue:
        def put(self, value):
            pass

        def get(self, *, timeout):
            raise KeyboardInterrupt

    class Worker:
        returncode: int | None = None

        def __init__(self):
            import io
            self.stdin, self.stdout, self.stderr = (io.StringIO() for _ in range(3))

        def wait(self, timeout=None):
            assert self.returncode is not None
            return self.returncode

    proc = Worker()

    def terminate(process):
        assert process is proc
        proc.returncode = -1

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'worker_spawn', lambda *args, **kwargs: proc)
    monkeypatch.setattr(isolated_worker, 'terminate', terminate)
    monkeypatch.setattr(rpc_grader.queue, 'Queue', InterruptedQueue)
    with pytest.raises(KeyboardInterrupt):
        rpc_grader.run_rpc('pass', 'assert True', None, 2, 256, None,
                           sandbox._limits_kwargs, sandbox._clean_env, sys.executable)
    assert proc.returncode == -1
    assert all(stream.closed for stream in (proc.stdin, proc.stdout, proc.stderr))

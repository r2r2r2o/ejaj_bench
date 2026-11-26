"""test_1498_broker_worker_concurrency_stays_within_fork_budget — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import threading
from localbench.tasks._internal import shard08_gh_file as _shard08_gh_file
from localbench.tasks import get_task

def test_broker_worker_concurrency_stays_within_fork_budget(monkeypatch):
    import threading
    import tomllib
    from concurrent.futures import ThreadPoolExecutor

    starter = threading.Barrier(8)
    active = peak = 0
    lock = threading.Lock()
    wait_for_contention = threading.Event()

    def candidate(_script, toml):
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
            if active >= 3:
                wait_for_contention.set()
        try:
            wait_for_contention.wait(timeout=0.1)
            version = tomllib.loads(toml)['project']['requires-python']
            return True, toml + version + '\n', 2, 'ok'
        finally:
            with lock:
                active -= 1

    monkeypatch.setattr(_shard08_gh_file, 'run_bash_sandboxed', lambda *a: (1.0, 'ok'))
    monkeypatch.setattr(_shard08_gh_file, 'run_candidate', candidate)
    task = get_task('gh-znajdz-konfiguracje')
    assert task is not None and task.solution
    answer = task.solution

    def evaluate(_index):
        starter.wait(timeout=5)
        return _shard08_gh_file.evaluator(answer)[0]

    with ThreadPoolExecutor(max_workers=8) as pool:
        assert list(pool.map(evaluate, range(8))) == [1.0] * 8
    assert peak <= 2


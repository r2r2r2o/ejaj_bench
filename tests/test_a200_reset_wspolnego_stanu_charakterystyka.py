"""Fikcyjny przeplot: reset współdzielonego obiektu nie izoluje dwóch prób."""
from concurrent.futures import ThreadPoolExecutor
import threading


def _interleave(shared: bool):
    lock = threading.Lock()
    global_state = {'n': 99}
    first_ready = threading.Event()
    second_ready = threading.Event()
    first_written = threading.Event()
    observed = []

    def run_a():
        state = global_state if shared else {'n': 99}
        # Każda próba resetuje swój obiekt, nawet pod blokadą.
        with lock:
            state['n'] = 0
        first_ready.set()
        assert second_ready.wait(5)
        with lock:
            state['n'] = 1
        first_written.set()

    def run_b():
        state = global_state if shared else {'n': 99}
        assert first_ready.wait(5)
        with lock:
            state['n'] = 0
        second_ready.set()
        assert first_written.wait(5)
        with lock:
            observed.append(state['n'])

    with ThreadPoolExecutor(max_workers=2) as executor:
        a = executor.submit(run_a)
        b = executor.submit(run_b)
        a.result(timeout=10)
        b.result(timeout=10)
    return observed


def test_reset_nie_zapewnia_izolacji_w_syntetycznym_przeplocie():
    assert _interleave(shared=True) == [1]
    assert _interleave(shared=False) == [0]

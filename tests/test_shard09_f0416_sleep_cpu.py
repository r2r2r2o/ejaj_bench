"""Regresja F0416: sleep zatrzymuje pętlę, ale nie spala CPU.

Kontrola: sleep(0.2) daje wall ~0.2 s przy cpu ~0 — zajęty rdzeń ma
osobną przyczynę (synchroniczne liczenie / await bez zawieszania).
Grader wymaga rozdzielenia przyczyn obu objawów.
"""
import time
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-asycon-oczekuje-w-petli'
CONFLATED = ('Pętla zdarzeń jest jednowątkowa. time.sleep blokuje wątek, więc program zużywa '
             'jeden rdzeń w 100% i zadania nie ruszają. asyncio.sleep oddaje sterowanie. '
             'Kod synchroniczny wypchnij przez to_thread albo run_in_executor; zadania przez '
             'create_task i gather współbieżnie.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_sleep_stalls_without_burning_cpu():
    t0, w0 = time.process_time(), time.perf_counter()
    time.sleep(0.2)
    cpu, wall = time.process_time() - t0, time.perf_counter() - w0
    assert wall >= 0.15
    assert cpu < wall * 0.5

def test_conflated_answer_loses_separation_group():
    assert _evaluate(get_task(KEY), CONFLATED)[0] == 0.83

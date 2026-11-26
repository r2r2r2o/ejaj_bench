"""test_1704_sleep_stalls_without_burning_cpu — wyodrębnione z tests/test_shard09_f0416_sleep_cpu.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import time

def test_sleep_stalls_without_burning_cpu():
    t0, w0 = time.process_time(), time.perf_counter()
    time.sleep(0.2)
    cpu, wall = time.process_time() - t0, time.perf_counter() - w0
    assert wall >= 0.15
    assert cpu < wall * 0.5


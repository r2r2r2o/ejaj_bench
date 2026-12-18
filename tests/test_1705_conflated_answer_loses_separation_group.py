"""test_1705_conflated_answer_loses_separation_group — wyodrębnione z tests/test_shard09_f0416_sleep_cpu.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import time
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-u-asycon-oczekuje-w-petli'


CONFLATED = ('Pętla zdarzeń jest jednowątkowa. time.sleep blokuje wątek, więc program zużywa '
             'jeden rdzeń w 100% i zadania nie ruszają. asyncio.sleep oddaje sterowanie. '
             'Kod synchroniczny wypchnij przez to_thread albo run_in_executor; zadania przez '
             'create_task i gather współbieżnie.')


def test_conflated_answer_loses_separation_group():
    # karta 551 (core-v1): rubryka ma dwie części; przypisanie zużycia CPU do sleep zeruje drugi punkt
    assert _evaluate(get_task(KEY), CONFLATED)[0] == 0.5


"""test_0531_httpx_question_and_grade_are_bound_to_the_historical_tag — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import os
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_httpx_question_and_grade_are_bound_to_the_historical_tag():
    key = 'gh-znajdz-zmienna-srodowiskowa'
    task = get_task(key)
    assert task is not None and '0.23.3' in task.prompt
    command = "gh api 'repos/encode/httpx/contents/httpx/_utils.py?ref=0.23.3'"
    answer = (
        f'```bash\n{command}\n```\n'
        'W `httpx/_utils.py` funkcja `get_logger` czyta `os.environ.get("HTTPX_LOG_LEVEL", "").upper()`. '
        'Przed importem ustaw `HTTPX_LOG_LEVEL=DEBUG`.'
    )
    assert grade(key, answer) == 1.0
    assert grade(key, answer.replace('_utils.py', '_config.py')) < PASS_THRESHOLD
    assert grade(key, answer.replace('?ref=0.23.3', '?ref=main')) < PASS_THRESHOLD
    assert grade(key, answer.replace('os.environ.get("HTTPX_LOG_LEVEL", "")', 'os.getenv("OTHER_VAR")')) < PASS_THRESHOLD


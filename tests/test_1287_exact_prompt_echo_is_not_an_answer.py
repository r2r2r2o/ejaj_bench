"""test_1287_exact_prompt_echo_is_not_an_answer — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['js-async-await','msbuild-directory-build','nuget-h-transitive-a-pin','aws-v-sqs-widocznosc','nhibernate-h-sesja-a-lazy'])
def test_exact_prompt_echo_is_not_an_answer(key):
    task=get_task(key)
    assert _evaluate(task,task.prompt)[0]==0


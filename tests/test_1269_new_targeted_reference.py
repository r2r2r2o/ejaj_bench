"""test_1269_new_targeted_reference — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['linux-potok','linux-grep-rygory','linux-grep-c','linux-awk-sum','linux-systemd','msbuild-config','msbuild-target','msbuild-dotnet-cli'])
def test_new_targeted_reference(key):
    t = get_task(key)
    score, detail = _evaluate(t, t.solution)
    assert score == 1, detail


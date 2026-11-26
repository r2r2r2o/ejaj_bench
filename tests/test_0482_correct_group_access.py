"""test_0482_correct_group_access — wyodrębnione z tests/test_audit_replay_0206_0209.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

PATTERN=r'(?P<date>\d{4}-\d{2}-\d{2}) (?P<severity>[A-Z]+) user=(?P<username>\w+)'


def wrap(explanation): return '```regex\n'+PATTERN+'\n```\n'+explanation


@pytest.mark.parametrize('explanation',["m.group('date')",'m.group(1)',"m['username']",'m.groupdict()'])
def test_correct_group_access(explanation):
    assert _evaluate(get_task('rx-nazwane-grupy'),wrap(explanation))[0]==1


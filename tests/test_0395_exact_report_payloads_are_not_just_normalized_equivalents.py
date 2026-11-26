"""test_0395_exact_report_payloads_are_not_just_normalized_equivalents — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_exact_report_payloads_are_not_just_normalized_equivalents():
 from replay_fixtures import REPLAY_ROWS, exact_payload
 cases = [row for row in REPLAY_ROWS if row['finding'] in ('F0010', 'F0013')]
 assert {row['finding'] for row in cases} == {'F0010', 'F0013'} and len(cases) == 2
 for case in cases:
  task = get_task(case['task'])
  assert task is not None
  assert _evaluate(task, exact_payload(case))[0] == 0


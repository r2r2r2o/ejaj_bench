"""test_1434_config_fixture_changes_its_content_hash — wyodrębnione z tests/test_shard08_code_manifest_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
from localbench.tasks import get_task
from localbench.tasks_version import sygnatura_zadania

def test_config_fixture_changes_its_content_hash():
 t=copy.copy(get_task('clean-bledy'))
 r1=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 t.data_files={**t.data_files,'shard08-valid-config.txt':'inny tekst\n'}
 r2=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 assert r1['content']!=r2['content']


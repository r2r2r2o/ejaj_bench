"""Fixture config musi wpłynąć na wersję właściwego zadania."""
import copy
from localbench.tasks import get_task
from localbench.tasks_version import sygnatura_zadania


def test_config_fixture_changes_its_content_hash():
 t=copy.copy(get_task('clean-bledy'))
 r1=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 t.data_files={**t.data_files,'shard08-valid-config.txt':'inny tekst\n'}
 r2=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 assert r1['content']!=r2['content']


def test_config_logging_capture_fingerprinted():
 t=get_task('clean-bledy')
 result=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 assert 'shard08:rpc-root-logging-capture-v1' in result['behaviour']

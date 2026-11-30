"""A383: ścieżka źródła manifestu musi odpowiadać bieżącemu modułowi."""
import json
from pathlib import Path
from tools import v3_audyt


def test_inna_sciezka_zrodla_nie_przechodzi(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'manifest/task-spec-v3.json'
    read_text = Path.read_text
    data = json.loads(read_text(path, encoding='utf8'))
    first = next(iter(data['tasks']))
    assert data['tasks'][first]['source_path']
    data['tasks'][first]['source_path'] = 'localbench/tasks/fikcyjna.py'
    fake = json.dumps(data, ensure_ascii=False)
    def mocked(self, *args, **kwargs):
        return fake if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'manifest_i_spec_per_task')
    assert code == 1 and not section['ok']

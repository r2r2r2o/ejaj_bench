"""A382: audyt musi sprawdzić zgodność kluczy i ważnych pól manifestu."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt


@pytest.mark.parametrize('variant', ['nadmiarowy_task', 'obca_grupa', 'licznik_grupy', 'schema', 'level'])
def test_sprzecznosc_manifestu_nie_jest_ok(variant, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'manifest/task-spec-v3.json'
    read_text = Path.read_text
    data = json.loads(read_text(path, encoding='utf8'))
    first = next(iter(data['tasks']))
    if variant == 'nadmiarowy_task':
        data['tasks']['fikcyjny-task'] = {}
    elif variant == 'obca_grupa':
        data['tasks'][first]['capability_group'] = 'inna_grupa'
    elif variant == 'licznik_grupy':
        group = next(iter(data['capability_groups']))
        data['capability_groups'][group] += 1
    elif variant == 'schema':
        data['tasks'][first]['answer_schema']['typ'] = 'number'
    else:
        data['tasks'][first]['level'] = 6 if data['tasks'][first]['level'] != 6 else 1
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

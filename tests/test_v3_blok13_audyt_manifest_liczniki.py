"""A384: agregaty manifestu nie mogą być sprzeczne ani mieć błędnego typu."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt


@pytest.mark.parametrize('variant', ['liczba_ksztaltu', 'bool_licznika', 'float_licznika', 'grupy_null', 'ksztalty_null'])
def test_wadliwy_agregat_manifestu(variant, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'manifest/task-spec-v3.json'
    read_text = Path.read_text
    data = json.loads(read_text(path, encoding='utf8'))
    if variant == 'liczba_ksztaltu':
        data['leakage_shapes']['obiekt'] = 100
    elif variant == 'bool_licznika':
        data['leakage_flagged'] = False
    elif variant == 'float_licznika':
        data['task_count'] = 1786.0
    elif variant == 'grupy_null':
        data['capability_groups'] = None
    else:
        data['leakage_shapes'] = None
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

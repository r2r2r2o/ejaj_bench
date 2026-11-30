"""A380: audyt nie potwierdza dokumentów z powtórzonymi kluczami."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt

pytestmark = pytest.mark.usefixtures('v3_notes')


@pytest.mark.parametrize('variant,section', [
    ('manifest_task_count', 'manifest_i_spec_per_task'),
    ('trudnosc_meta', 'trudnosc_float_B_do_U'),
    ('manifest_nie_json', 'manifest_i_spec_per_task'),
    ('manifest_tablica', 'manifest_i_spec_per_task'),
    ('trudnosc_nie_json', 'trudnosc_float_B_do_U'),
    ('trudnosc_tablica', 'trudnosc_float_B_do_U'),
])
def test_podwojone_pole_w_danych_nie_jest_ok(variant, section, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = (v3_audyt.ROOT / 'manifest/task-spec-v3.json' if variant.startswith('manifest')
            else v3_audyt.NOTES / 'ocena_trudnosci.json')
    read_text = Path.read_text
    real = read_text(path, encoding='utf8')
    if variant == 'manifest_task_count':
        assert '"task_count": 1786,' in real
        fake = real.replace('"task_count": 1786,', '"task_count": 0,\n  "task_count": 1786,', 1)
    elif variant == 'trudnosc_meta':
        assert '"meta": {' in real
        fake = real.replace('"meta": {', '"meta": null,\n  "meta": {', 1)
    elif variant.endswith('nie_json'):
        fake = '{'
    else:
        fake = '[]'
    def mocked(self, *args, **kwargs):
        return fake if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    check = next(x for x in report['checks'] if x['nazwa'] == section)
    assert code == 1 and not report['ok'] and not check['ok']
    assert check['policzone'] == 0
    assert check['bledy_liczba'] > 0

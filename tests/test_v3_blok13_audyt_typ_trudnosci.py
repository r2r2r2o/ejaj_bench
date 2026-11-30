"""A381: bool i niepoprawne wartości trudności nie mogą przejść audytu."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt

pytestmark = pytest.mark.usefixtures('v3_notes')


@pytest.mark.parametrize('value', [False, True, None, '0.4', 'tekst', 1e400])
def test_wadliwa_wartosc_trudnosci(value, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.NOTES / 'ocena_trudnosci.json'
    read_text = Path.read_text
    data = json.loads(read_text(path, encoding='utf8'))
    key = next(iter(data['trudnosc_float']))
    data['trudnosc_float'][key] = value
    if value == float('inf'):
        # 1e400 jest poprawną składnią JSON, lecz float w Pythonie staje się inf.
        fake = json.dumps(data, ensure_ascii=False).replace('Infinity', '1e400')
    else:
        fake = json.dumps(data, ensure_ascii=False)
    def mocked(self, *args, **kwargs):
        return fake if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    check = next(x for x in report['checks'] if x['nazwa'] == 'trudnosc_float_B_do_U')
    assert code == 1 and not report['ok'] and not check['ok']
    assert check['policzone'] == len(data['trudnosc_float'])


@pytest.mark.parametrize('value', [0, 1])
def test_poprawne_liczbowe_granice_pozostaja_dopuszczone(value, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.NOTES / 'ocena_trudnosci.json'
    read_text = Path.read_text
    data = json.loads(read_text(path, encoding='utf8'))
    key = next(iter(data['trudnosc_float']))
    data['trudnosc_float'][key] = value
    data['meta']['statystyki']['srednia'] = round(sum(data['trudnosc_float'].values()) / len(data['trudnosc_float']), 3)
    data['tasks'][key].update({
        'trudnosc_float': value,
        'proponowany_level': 1 if value == 0 else 6,
        'proponowana_litera': 'B' if value == 0 else 'U',
        'przedzial': '[0.00,0.17)' if value == 0 else '[0.83,1.00]',
    })
    # Wartości graniczne muszą być zgodne w obu polach tego samego JSON-u.
    fake = json.dumps(data, ensure_ascii=False)
    def mocked(self, *args, **kwargs):
        return fake if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    check = next(x for x in json.loads(read_text(output, encoding='utf8'))['checks']
                 if x['nazwa'] == 'trudnosc_float_B_do_U')
    assert code == 0 and check['ok']

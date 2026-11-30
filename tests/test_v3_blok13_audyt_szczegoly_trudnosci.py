"""A388: mapa i opis wiersza w JSON muszą być spójne."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt


@pytest.mark.parametrize('variant', ['letter', 'level', 'value', 'interval', 'missing', 'extra', 'null'])
def test_wadliwy_rekord_oceny(variant, monkeypatch, tmp_path, capsys, v3_notes_documents):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_notes_documents / 'ocena_trudnosci.json'
    original = Path.read_text
    data = json.loads(original(path, encoding='utf8'))
    key = next(iter(data['tasks']))
    if variant == 'letter': data['tasks'][key]['proponowana_litera'] = 'U'
    elif variant == 'level': data['tasks'][key]['proponowany_level'] = True
    elif variant == 'value': data['tasks'][key]['trudnosc_float'] = 0.99
    elif variant == 'interval': data['tasks'][key]['przedzial'] = '??'
    elif variant == 'missing': del data['tasks'][key]
    elif variant == 'extra': data['tasks']['task-nieistniejacy'] = {}
    else: data['tasks'] = None
    fake = json.dumps(data, ensure_ascii=False)
    def mocked(self, *args, **kwargs):
        return fake if self == path else original(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    out = tmp_path / 'out.json'
    code = v3_audyt.main(output=out, block=13, notes=v3_notes_documents)
    capsys.readouterr()
    report = json.loads(original(out, encoding='utf8'))
    check = next(c for c in report['checks'] if c['nazwa'] == 'trudnosc_float_B_do_U')
    assert code == 1 and not check['ok']

"""A379: kolejka audytu nie może mieć niejednoznacznych pól JSON."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt

pytestmark = pytest.mark.usefixtures('v3_notes')


@pytest.mark.parametrize('variant', ['powtorzony_count', 'powtorzone_paths', 'nie_json', 'tablica', 'paths_nie_tekst', 'nan'])
def test_niejednoznaczna_lub_wadliwa_kolejka(variant, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.NOTES / 'kolejka.json'
    read_text = Path.read_text
    real = read_text(path, encoding='utf8')
    if variant == 'powtorzony_count':
        simulated = real.replace('"count": 1786', '"count": 0,\n  "count": 1786', 1)
        assert simulated != real
    elif variant == 'powtorzone_paths':
        assert '"paths": [' in real
        simulated = real.replace('"paths": [', '"paths": [],\n  "paths": [', 1)
    elif variant == 'nie_json':
        simulated = '{'
    elif variant == 'tablica':
        simulated = '[]'
    elif variant == 'paths_nie_tekst':
        simulated = '{"paths": [null]}'
    else:
        simulated = '{"paths": [], "nie_liczba": NaN}'
    def mocked(self, *args, **kwargs):
        return simulated if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1 and not report['ok'] and not section['ok']

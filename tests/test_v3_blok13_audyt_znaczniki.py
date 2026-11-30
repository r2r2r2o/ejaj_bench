"""A377: audyt ma rozpoznać wadliwe znaczniki, nie tylko ich fragment."""
import json
from pathlib import Path

import pytest
from tools import v3_audyt, v3_migracja


@pytest.mark.parametrize('variant', ['drugi_begin', 'drugi_end', 'inny_komentarz', 'wciecie_begin'])
def test_wadliwy_znacznik_nie_przechodzi_audytu(variant, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'localbench/tasks/cloud/0239_aws-iam-least-privilege_E.py'
    read_text = Path.read_text
    real = read_text(path, encoding='utf8')
    assert real.count(v3_migracja.BEGIN) == 1
    if variant == 'drugi_begin':
        simulated = v3_migracja.BEGIN + '\n' + real
    elif variant == 'drugi_end':
        simulated = real + '\n' + v3_migracja.END + '\n'
    elif variant == 'inny_komentarz':
        simulated = real.replace(v3_migracja.BEGIN, '# obcy TASK-SPEC-V3 BEGIN', 1)
    else:
        simulated = real.replace(v3_migracja.BEGIN, ' ' + v3_migracja.BEGIN, 1)
    def mocked_read_text(self, *args, **kwargs):
        if self == path:
            return simulated
        return read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked_read_text)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1 and not section['ok']

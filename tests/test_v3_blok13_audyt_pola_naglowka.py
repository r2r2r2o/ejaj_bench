"""A378: pola nagłówka nie mogą być brakujące, obce ani powtórzone."""
import json
from pathlib import Path

import pytest
from tools import v3_audyt


@pytest.mark.parametrize('variant', ['brak_schema', 'zla_grupa', 'inna_schema', 'duplikat_grupy', 'duplikat_json'])
def test_nieprawidlowe_pola_naglowka(variant, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'localbench/tasks/cloud/0239_aws-iam-least-privilege_E.py'
    read_text = Path.read_text
    real = read_text(path, encoding='utf8')
    schema_line = next(line for line in real.splitlines() if line.startswith('# answer_schema='))
    group_line = next(line for line in real.splitlines() if line.startswith('# capability_group='))
    if variant == 'brak_schema':
        simulated = real.replace(schema_line + '\n', '', 1)
    elif variant == 'zla_grupa':
        simulated = real.replace(group_line, '# capability_group=obca_grupa', 1)
    elif variant == 'inna_schema':
        simulated = real.replace(schema_line, '# answer_schema={"typ":"number"}', 1)
    elif variant == 'duplikat_grupy':
        simulated = real.replace(group_line, '# capability_group=obca_grupa\n' + group_line, 1)
    else:
        schema = json.loads(schema_line.split('=', 1)[1])
        simulated_json = '{"typ":"obcy",' + json.dumps(schema, ensure_ascii=False)[1:]
        simulated = real.replace(schema_line, '# answer_schema=' + simulated_json, 1)
    def mocked(self, *args, **kwargs):
        return simulated if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(read_text(output, encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1 and not section['ok']


def test_rownowazny_json_z_innymi_spacjami_i_kolejnoscia(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path = v3_audyt.ROOT / 'localbench/tasks/cloud/0239_aws-iam-least-privilege_E.py'
    read_text = Path.read_text
    real = read_text(path, encoding='utf8')
    schema_line = next(line for line in real.splitlines() if line.startswith('# answer_schema='))
    schema = json.loads(schema_line.split('=', 1)[1])
    schema_reversed = dict(reversed(list(schema.items())))
    replacement = '# answer_schema=' + json.dumps(schema_reversed, ensure_ascii=False)
    assert replacement != schema_line
    simulated = real.replace(schema_line, replacement, 1)
    def mocked(self, *args, **kwargs):
        return simulated if self == path else read_text(self, *args, **kwargs)
    monkeypatch.setattr(Path, 'read_text', mocked)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    section = next(x for x in json.loads(read_text(output, encoding='utf8'))['checks']
                   if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 0 and section['ok']

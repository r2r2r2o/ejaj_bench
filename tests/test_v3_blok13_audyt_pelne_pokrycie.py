"""B209: sukces nie może oznaczać pustej albo powtórzonej kolejki."""
import json
import shutil

import pytest
from tools import v3_audyt


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


@pytest.mark.parametrize('variant', ['pusta', 'brak', 'duplikat', 'zly_count'])
def test_niepelna_lub_sprzeczna_kolejka_nie_jest_ok(variant, tmp_path, capsys, v3_notes_documents):
    original = v3_notes_documents
    queue = json.loads((original / 'kolejka.json').read_text(encoding='utf8'))
    if variant == 'pusta':
        queue['paths'] = []
    elif variant == 'brak':
        queue['paths'] = queue['paths'][:-1]
    elif variant == 'duplikat':
        queue['paths'] = queue['paths'][:-1] + queue['paths'][:1]
    else:
        queue['count'] = 0
    (tmp_path / 'kolejka.json').write_text(json.dumps(queue, ensure_ascii=False), encoding='utf8')
    shutil.copyfile(original / 'ocena_trudnosci.json', tmp_path / 'ocena_trudnosci.json')
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13, notes=tmp_path)
    first = json.loads(capsys.readouterr().out.splitlines()[0])
    report = json.loads(output.read_text(encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1
    assert first['wszystkie_ok'] is False
    assert report['ok'] is False
    assert section['ok'] is False
    assert section['bledy_liczba'] > 0

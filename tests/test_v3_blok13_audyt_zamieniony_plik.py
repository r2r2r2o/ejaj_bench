"""A376: unikalne nagłówki nie wystarczą do potwierdzenia ich plików."""
import json
import shutil
from tools import v3_audyt


def test_zastapienie_pliku_kopia_z_obcym_naglowkiem(monkeypatch, tmp_path, capsys, v3_notes_documents):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    original = v3_notes_documents
    queue = json.loads((original / 'kolejka.json').read_text(encoding='utf8'))
    source = v3_audyt.ROOT / queue['paths'][0]
    text = source.read_text(encoding='utf8')
    from_key, to_key = 'aws-iam-least-privilege', 'aws-s3-policy-public'
    assert '# key=' + from_key in text
    forged = tmp_path / 'forged.py'
    forged.write_text(text.replace('# key=' + from_key, '# key=' + to_key, 1), encoding='utf8')
    queue['paths'][1] = str(forged)
    assert len(queue['paths']) == len(set(queue['paths'])) == 1786
    (tmp_path / 'kolejka.json').write_text(json.dumps(queue, ensure_ascii=False), encoding='utf8')
    shutil.copyfile(original / 'ocena_trudnosci.json', tmp_path / 'ocena_trudnosci.json')
    monkeypatch.setattr(v3_audyt, 'NOTES', tmp_path)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    report = json.loads(output.read_text(encoding='utf8'))
    section = next(x for x in report['checks'] if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1
    assert report['ok'] is False and section['ok'] is False


def test_rozjazd_statycznego_klucza_i_naglowka(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    from tools import v3_migracja
    original = v3_migracja._key_z_pliku
    path = v3_audyt.ROOT / 'localbench/tasks/cloud/0239_aws-iam-least-privilege_E.py'
    def changed(p):
        return 'aws-s3-policy-public' if p == path else original(p)
    monkeypatch.setattr(v3_migracja, '_key_z_pliku', changed)
    output = tmp_path / 'out.json'
    code = v3_audyt.main(output=output, block=13)
    capsys.readouterr()
    section = next(x for x in json.loads(output.read_text(encoding='utf8'))['checks']
                   if x['nazwa'] == 'komentarze_TASK_SPEC_V3')
    assert code == 1
    assert any('klucz naglowka rozny od statycznego Task' in e for e in section['bledy'])

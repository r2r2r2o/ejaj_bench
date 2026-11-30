"""Komunikaty odróżniają deklarację identyfikatora od autentykacji."""
import json
from localbench import cli


def test_merge_help_nie_nazywa_pomiarow_zweryfikowanymi(capsys):
    try:
        cli.main(['merge', '--help'])
    except SystemExit as exc:
        assert exc.code == 0
    help_text = capsys.readouterr().out
    assert 'deklaracj' in help_text
    assert 'zweryfikowan' not in help_text


def test_resume_rozne_nazwy_i_rowne_id_nie_potwierdzaja_podmiany(tmp_path, capsys):
    docs = []
    for name in ('A', 'B'):
        docs.append({'models': [{'name': name, 'quality': {'run_spec_id': 'fake-id',
                     'planned_keys': ['k'], 'tasks': [{'key': 'k', 'score': 1.0, 'level': 1, 'domain': 'fake'}]}}]})
    base, patch, out = [tmp_path / x for x in ('base.json', 'patch.json', 'out.json')]
    base.write_text(json.dumps(docs[0]), encoding='utf-8')
    patch.write_text(json.dumps(docs[1]), encoding='utf-8')
    rc = cli.main(['resume', str(base), str(patch), '--out', str(out)])
    text = capsys.readouterr().out.lower()
    assert rc == 2 and not out.exists()
    assert 'model łatki nie występuje w bazie' in text
    assert 'podmieniony' not in text and 'wchodzi do hasha' not in text

"""Ochrona kopii danych trudności przed wyjściem audytu (bez prawdziwych zapisów)."""
import os
import shutil
import pytest
from tools import v3_audyt

pytestmark = pytest.mark.usefixtures('v3_notes')


@pytest.mark.parametrize('alias', ['same','symlink','hardlink'])
def test_odmowa_nadpisania_kopii_csv(alias,tmp_path,monkeypatch,capsys,symlink_or_skip,v3_notes_documents):
    notes=tmp_path/'notes';notes.mkdir()
    for name in ('kolejka.json','ocena_trudnosci.json','ocena_trudnosci.csv'):
        shutil.copyfile(v3_notes_documents/name,notes/name)
    csv=notes/'ocena_trudnosci.csv';before=csv.read_bytes()
    out=tmp_path/'out.json'
    if alias=='same':out=csv
    elif alias=='symlink':symlink_or_skip(out, csv)
    else:os.link(csv,out)
    monkeypatch.setattr(v3_audyt,'NOTES',notes)
    monkeypatch.setenv('LOCALBENCH_V3','1')
    result=v3_audyt.main(output=out,block=13)
    capsys.readouterr()
    assert csv.read_bytes()==before
    assert result==2


def test_przyszla_nazwa_csv_chroniona(tmp_path,monkeypatch,capsys,v3_notes_documents):
    notes=tmp_path/'notes';notes.mkdir()
    for name in ('kolejka.json','ocena_trudnosci.json'):
        shutil.copyfile(v3_notes_documents/name,notes/name)
    csv=notes/'ocena_trudnosci.csv'
    monkeypatch.setattr(v3_audyt,'NOTES',notes)
    monkeypatch.setenv('LOCALBENCH_V3','1')
    assert v3_audyt.main(output=csv,block=13)==2
    assert not csv.exists()
    capsys.readouterr()


def test_informacja_o_ochronie_a_nie_o_walidacji_csv():
    readme=(v3_audyt.ROOT/'README.md').read_text(encoding='utf8')
    assert 'dodatkowo chroni nazwę kopii `ocena_trudnosci.csv`' in readme
    assert 'nie waliduje zawartości CSV' in readme

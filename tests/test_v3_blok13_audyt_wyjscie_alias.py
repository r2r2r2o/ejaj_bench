"""A396: bezpieczeństwo wyjścia na kopiach danych w tmp, nigdy oryginałach."""
import os
import shutil
from pathlib import Path
import pytest
from tools import v3_audyt

pytestmark = pytest.mark.usefixtures('v3_notes')


@pytest.mark.parametrize('name', ['kolejka.json','ocena_trudnosci.json'])
@pytest.mark.parametrize('alias', ['same','symlink','hardlink'])
def test_wyjscie_nie_nadpisuje_wejscia(name, alias, tmp_path, monkeypatch, capsys, symlink_or_skip, v3_notes_documents):
    notes=tmp_path/'notes';notes.mkdir()
    for filename in ('kolejka.json','ocena_trudnosci.json'):
        shutil.copyfile(v3_notes_documents/filename,notes/filename)
    original=(notes/name).read_bytes()
    monkeypatch.setattr(v3_audyt,'NOTES',notes)
    monkeypatch.setenv('LOCALBENCH_V3','1')
    output=tmp_path/'out.json'
    if alias=='same': output=notes/name
    elif alias=='symlink': symlink_or_skip(output, notes/name)
    else: os.link(notes/name,output)
    code=v3_audyt.main(output=output,block=13)
    capsys.readouterr()
    assert (notes/name).read_bytes()==original
    assert code==2


def test_odrebna_sciezka_jest_dopuszczona(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv('LOCALBENCH_V3','1')
    output=tmp_path/'out.json'
    assert v3_audyt.main(output=output,block=13)==0
    assert output.is_file()
    capsys.readouterr()


@pytest.mark.parametrize('alias',['same','symlink','hardlink'])
def test_funkcja_wykrywa_alias_fikcyjnego_manifestu_lub_zrodla(alias,tmp_path,symlink_or_skip):
    source=tmp_path/'task.py';source.write_bytes(b'oryginal')
    output=tmp_path/'out.json'
    if alias=='same': output=source
    elif alias=='symlink': symlink_or_skip(output, source)
    else: os.link(source,output)
    assert v3_audyt._wyjscie_koliduje(output,[source])
    assert source.read_bytes()==b'oryginal'


def test_ponowna_kontrola_powstrzymuje_zapis(tmp_path,monkeypatch,capsys):
    monkeypatch.setenv('LOCALBENCH_V3','1')
    checks=[]
    def changing_state(output, inputs):
        checks.append((output,inputs))
        return len(checks)==2
    monkeypatch.setattr(v3_audyt,'_wyjscie_koliduje',changing_state)
    output=tmp_path/'out.json'
    assert v3_audyt.main(output=output,block=13)==2
    assert len(checks)==2 and not output.exists()
    capsys.readouterr()


def test_petla_symlinkow_jest_odrzucana(tmp_path, symlink_or_skip):
    output=tmp_path/'petla';symlink_or_skip(output, output)
    assert v3_audyt._wyjscie_koliduje(output,[tmp_path/'in.json'])


def test_wejscia_w_main_obejmuja_manifest_i_moduly(tmp_path,monkeypatch,capsys):
    from localbench.tasks import _modules
    protected=[]
    def spy(output, inputs):
        protected.extend(inputs)
        return True
    monkeypatch.setattr(v3_audyt,'_wyjscie_koliduje',spy)
    assert v3_audyt.main(output=tmp_path/'out.json',block=13)==2
    assert v3_audyt.ROOT/'manifest'/'task-spec-v3.json' in protected
    domain,name=_modules.MODULES[0].split('.',1)
    assert v3_audyt.ROOT/'localbench'/'tasks'/domain/(name+'.py') in protected
    assert v3_audyt.NOTES/'ocena_trudnosci.csv' in protected
    assert v3_audyt.DIFFICULTY_DATA in protected
    assert len(protected)==len(_modules.MODULES)+6
    capsys.readouterr()


def test_readme_ostrzezenia_o_zakresie():
    text=(v3_audyt.ROOT/'README.md').read_text(encoding='utf8')
    assert 'kontrola jest powtarzana' in text.lower()
    assert 'przekierowaniem stdout przez powłokę' in text
    assert 'inne istniejące pliki mogą zostać nadpisane' in text

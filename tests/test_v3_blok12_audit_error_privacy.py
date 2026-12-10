"""Błąd odczytu nie powinien odbijać nazwy prywatnej ścieżki/klucza JSON."""
import json,subprocess,sys
from pathlib import Path
import pytest
from proc_zegar import zegar
ROOT=Path(__file__).resolve().parents[1]
TOOLS=['audyt_runspec_integrity.py','audyt_resume_metadata.py']


def cli(tool,path):
    return subprocess.run([sys.executable,str(ROOT/'tools'/tool),str(path)],
                          capture_output=True,text=True,timeout=zegar(20))


@pytest.mark.parametrize('tool',TOOLS)
def test_missing_path_is_not_echoed(tool,tmp_path):
    proc=cli(tool,tmp_path/'FIKCYJNY_SEKRET_NAZWA_PLIKU.json')
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'
    assert 'FIKCYJNY_SEKRET_NAZWA_PLIKU' not in proc.stdout+proc.stderr


@pytest.mark.parametrize('tool',TOOLS)
def test_duplicate_json_key_is_not_echoed(tool,tmp_path):
    p=tmp_path/'x.json'
    p.write_text('{"FIKCYJNY_SEKRET_KLUCZ":1,"FIKCYJNY_SEKRET_KLUCZ":2}')
    proc=cli(tool,p)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'
    assert 'duplikat klucza JSON' in proc.stdout
    assert 'FIKCYJNY_SEKRET_KLUCZ' not in proc.stdout+proc.stderr


@pytest.mark.parametrize('tool',TOOLS)
def test_malformed_json_not_echoed(tool,tmp_path):
    p=tmp_path/'x.json';p.write_text('{"FIKCYJNY_SEKRET_WARTOSC":')
    proc=cli(tool,p)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'
    assert 'FIKCYJNY_SEKRET_WARTOSC' not in proc.stdout+proc.stderr

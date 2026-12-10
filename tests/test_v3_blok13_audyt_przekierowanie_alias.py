"""Dane testowe tmp: przekierowanie jest otwierane przed startem audytora."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest
from proc_zegar import zegar

ROOT=Path(__file__).resolve().parents[1]
TOOLS=['audyt_licznikow_pokrycia.py','audyt_podsumowania_jakosci.py']


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')


def test_readme_ostrzega_przed_przekierowaniem_na_wejscie():
    text=(ROOT/'README.md').read_text(encoding='utf8')
    assert 'Powłoka otwiera przekierowanie wyjścia przed uruchomieniem programu' in text
    assert 'hardlink' in text and 'symlink' in text


def call(script, input_path, output_path):
    # Ten sam porządek co przy `>`: rodzic otwiera uchwyt z obcięciem,
    # następnie podproces dziedziczy stdout. Bez zależności od wariantu Bash.
    with output_path.open('wb') as stdout:
        return subprocess.run([sys.executable, str(ROOT/'tools'/script), str(input_path)],
                              stdout=stdout, stderr=subprocess.PIPE, timeout=zegar(20))


@pytest.mark.parametrize('script',TOOLS)
@pytest.mark.parametrize('alias',['same','hardlink','symlink'])
def test_przekierowanie_obcina_alias_przed_odczytem(script,alias,tmp_path,symlink_or_skip):
    input_path=tmp_path/'wejscie.json'
    original=b'{"models": [{"name": "synthetic-marker", "quality": {}}]}'
    input_path.write_bytes(original)
    out_path=tmp_path/'out.json'
    if alias=='same':out_path=input_path
    elif alias=='hardlink':os.link(input_path,out_path)
    else:symlink_or_skip(out_path,input_path)
    proc=call(script,input_path,out_path)
    assert proc.returncode==2
    assert input_path.read_bytes()!=original
    result=json.loads(input_path.read_text())
    assert result['status']=='nieznany'


@pytest.mark.parametrize('script',TOOLS)
def test_oddzielny_plik_nie_zmienia_wejscia(script,tmp_path):
    input_path=tmp_path/'wejscie.json'; output=tmp_path/'inne.json'
    original=b'{"models": []}';input_path.write_bytes(original)
    proc=call(script,input_path,output)
    assert proc.returncode==2 and input_path.read_bytes()==original
    assert json.loads(output.read_text())['status']=='niepelne_dane'

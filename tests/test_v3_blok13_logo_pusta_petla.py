"""Pusta pętla Logo nie może wykonywać powtórzeń bez zużycia budżetu."""
import pytest
from localbench import logo


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


def test_pusty_blok_nie_uruchamia_sie_per_iteracja(monkeypatch):
    calls=[]
    def spy(self, tokens, env, depth):
        calls.append((tokens, depth))
    monkeypatch.setattr(logo.Interpreter, '_run_tokens', spy)
    vm=logo.Interpreter('repeat 3 []')
    turtle=vm.run()
    assert calls==[]
    assert vm.steps==1
    assert (turtle.x,turtle.y,turtle.heading,turtle.segments)==(0.0,0.0,90.0,[])


def test_pusty_blok_dodatni_zachowuje_limit_glebokosci():
    vm=logo.Interpreter('repeat 1 []')
    with pytest.raises(logo.LogoError,match='limit rekurencji'):
        vm._statement({},logo.MAX_DEPTH)


def test_zerowy_blok_nie_wchodzi_w_glab_nawet_na_limicie():
    vm=logo.Interpreter('repeat 0 []')
    vm._statement({},logo.MAX_DEPTH)
    assert vm.steps==1


def test_niepusty_blok_nadal_zuzywa_limit_instrukcji(monkeypatch):
    monkeypatch.setattr(logo,'MAX_STEPS',3)
    result=logo.run_logo('repeat 5 [fd 1]')
    assert not result['ok'] and 'zbyt wiele kroków' in result['error']


def test_niefinitywny_licznik_nadal_wymaga_konwersji():
    vm=logo.Interpreter('repeat '+('9'*400)+' []')
    with pytest.raises(OverflowError):
        vm.run()


def test_dokumentacja_nie_obiecuje_pelnej_izolacji():
    from pathlib import Path
    readme=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    assert 'nie wszystkie zadania z domeny logo są' in readme.lower()
    assert 'nie oznacza braku jakiejkolwiek interpretacji wejścia' in readme
    assert 'Limit instrukcji nie jest ogólnym limitem czasu ani pamięci' in readme


def test_duza_pusta_petla_konczy_sie_w_podprocesie():
    import subprocess
    import sys
    program = ("from localbench.logo import Interpreter; "
               "vm=Interpreter('repeat 1000000000000 []'); vm.run(); "
               "assert vm.steps == 1")
    completed=subprocess.run([sys.executable, '-c', program], capture_output=True,
                             text=True, timeout=10, check=False)
    assert completed.returncode==0, completed.stderr

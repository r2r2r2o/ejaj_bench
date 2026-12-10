"""Kontrakt `tests/proc_zegar.py` + inwarianta: dziecko-Python nie ma gołego zegara.

Wywołało to odmowę pod `pytest -n 4`:
`test_resume_sprzeczne_ref.py::test_brak_opcjonalnych_pol_i_roznice_sciezek...`
rzuciła `subprocess.TimeoutExpired` na watchdogu 30 s. Pomiar tego samego
podprocesu: 11,8-13,0 s bez obciążenia, 16,2-18,6 s pod obciążeniem CPU, >30 s
przy czterech workerach startujących jednocześnie. Sprawdzam więc trzy rzeczy:
że skalowanie działa, że przebieg szeregowy NIE zmienia się o sekundę, i że nikt
nie wróci do twardej liczby przy dziecku płacącym ~12 s.
"""
from __future__ import annotations

import ast
import os
import pathlib

import pytest

from proc_zegar import workers, zegar

TESTS = pathlib.Path(__file__).resolve().parent
KANDYDACI = {"run", "Popen", "check_output", "check_call"}


@pytest.mark.skipif(os.environ.get("PYTEST_XDIST_WORKER") is not None,
                    reason="pod xdistem `workers() > 1` to fakt, nie regresja")
def test_bez_xdistu_zegar_zwraca_wartosc_bazowa():
    """Szczegolnie wazny warunek: szeregowa bramka nie zmienia sie o ani jedna sekunde.

    `skipif` jest konieczne, nie ozdobne: pierwszy szkic tego testu mial sama
    asercje `workers() == 1` i odmawial w kazdym z trzech przebiegow `-n 4`,
    bo pod xdistem ta rownosc jest z definicji false. Test, ktory krzyczy wlasnie
    wowczas, gdy uruchomiono go w trybie, ktorego dotyczy, jest szumem — a mysl
    byla dokladnie taka, by sprawdzic zachowanie rowolegle.
    """
    assert workers() == 1
    assert zegar(30) == 30
    assert zegar() == 30


@pytest.mark.skipif(os.environ.get("PYTEST_XDIST_WORKER") is None,
                    reason="pytanie dotyczy wytacznie przebiegu rownoleglego")
def test_pod_xdistem_licznik_odczytuje_sie_z_srodowiska():
    """Druga polowa tego samego faktu: `PYTEST_XDIST_WORKER_COUNT` jest widoczne w tescie."""
    assert workers() == int(os.environ["PYTEST_XDIST_WORKER_COUNT"])
    assert workers() > 1


@pytest.mark.parametrize("licznik,oczekiwane", [("2", 60), ("4", 120), ("1", 30)])
def test_liczba_workerow_skala_watchdog_linowo(monkeypatch, licznik, oczekiwane):
    monkeypatch.setenv("PYTEST_XDIST_WORKER_COUNT", licznik)
    assert zegar(30) == oczekiwane


@pytest.mark.parametrize("smiec", ["", "cztery", "-1", "0"])
def test_smieciowa_zmienna_srodowiskowa_nie_podnosi_budzetu(monkeypatch, smiec):
    """Zmienna z `.env` nie może wydłużyć testu ani dać ujemnego limitu."""
    monkeypatch.setenv("PYTEST_XDIST_WORKER_COUNT", smiec)
    assert zegar(30) == 30


def _wywolania_dzieci_python():
    """(plik, linia, argv, keyword timeout) dla wywołań subprocess z `sys.executable`."""
    for plik in sorted(TESTS.glob("test_*.py")):
        drzewo = ast.parse(plik.read_text(encoding="utf-8"))
        for wezel in ast.walk(drzewo):
            if not (isinstance(wezel, ast.Call) and isinstance(wezel.func, ast.Attribute)
                    and wezel.func.attr in KANDYDACI
                    and isinstance(wezel.func.value, ast.Name)
                    and wezel.func.value.id == "subprocess" and wezel.args):
                continue
            argv = ast.unparse(wezel.args[0])
            if "sys.executable" not in argv:
                continue
            kw = next((k for k in wezel.keywords if k.arg == "timeout"), None)
            yield plik, wezel.lineno, argv, kw


def test_dziecko_placace_ladowaniem_rejestru_nie_ma_golego_watchdoga():
    """Podproces `python -m localbench` / `python tools/...` NIE może mieć `timeout=<int>`.

    Dziecko płaci ~12 s (import rejestru 1,9-2,9 s + `compute_manifest` 9,09-12,62 s),
    więc twarda liczba to nie margines, tylko loteria na obciążonym hoście. MUSI być
    `zegar(...)`. Snippety `-c '...'` (~0,3 s) są świadomie poza zakresem: tam 30 s to
    margines stukrotny i skalowanie nic nie wnosi.
    """
    surowe = [(p.name, linia, getattr(kw.value, "value", None))
              for p, linia, argv, kw in _wywolania_dzieci_python()
              if kw is not None and ("localbench" in argv or "tools" in argv)
              and isinstance(getattr(kw.value, "value", None), int)]
    assert not surowe, "gołe zegary przy dziecku płacącym ~12 s: %s" % surowe[:6]


def test_kazde_zegar_ma_wartosc_bazowa_jawna():
    """`zegar()` bez argumentu to 30 s — wolę 30 zapisane niż 30 domyślne."""
    brak = [(p.name, linia) for p, linia, _argv, kw in _wywolania_dzieci_python()
            if kw is not None and isinstance(kw.value, ast.Call)
            and getattr(kw.value.func, "id", "") == "zegar" and not kw.value.args]
    assert not brak, "zegar() bez wartości bazowej: %s" % brak[:6]

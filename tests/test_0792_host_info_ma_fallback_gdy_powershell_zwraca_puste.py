"""test_0792_host_info_ma_fallback_gdy_powershell_zwraca_puste — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_host_info_ma_fallback_gdy_powershell_zwraca_puste(monkeypatch):
    """Raport nie może pokazywać „Sprzęt: ? | RAM: ? GB”, gdy da się to ustalić.

    Regresja z przebiegu 20261111-214702: raport na Windows miał
    „**Sprzęt / system:** ? | rdzenie: 12 | RAM: ? GB | Windows-11-...”.
    `host_info` miał już fallback (PowerShell, potem `wmic`), ale oba wołają
    zewnętrzny proces — przy zablokowanej polityce ExecutionPolicy albo po
    usunięciu `wmic` zwracają puste i nie było trzeciego poziomu. Dodane:
    rejestr (`ProcessorNameString`) dla CPU i `GlobalMemoryStatusEx` dla RAM,
    oba bez procesu potomnego.
    """
    import platform as _platform
    import subprocess as _subprocess

    from localbench import runner

    class Puste:
        stdout = ""
        returncode = 1

    def fake_run(*_a, **_k):
        return Puste()

    monkeypatch.setattr(_subprocess, "run", fake_run)

    # Bez /proc i bez PowerShell: funkcje muszą przynajmniej nie wybuchać.
    cpu = runner._cpu_model_fallback()
    ram = runner._ram_gb_fallback()
    assert cpu is None or isinstance(cpu, str)
    assert ram is None or isinstance(ram, float)

    # Na Linuksie /proc działa, więc host_info musi zwracać komplet.
    if _platform.system() == "Linux":
        info = runner.host_info()
        assert info.get("cpu_model"), "brak cpu_model mimo /proc/cpuinfo"
        assert info.get("ram_gb"), "brak ram_gb mimo /proc/meminfo"


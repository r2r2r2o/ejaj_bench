"""Watchdog podprocesów w testach — skalowany o liczbę workerów xdist.

Dlaczego to istnieje (pomiar, 2026-12-10): `tests/test_resume_sprzeczne_ref.py`
odmówił pod `pytest -n 4` z `subprocess.TimeoutExpired` na watchdogzie 30 s.
Ten sam podproces (`python -m localbench resume`) liczony osobno:

    bez obciążenia            11,8 – 13,0 s
    4 procesory zaprzątnięte  16,2 – 18,6 s
    `pytest -n 4`             > 30 s  -> odmowa

Stałe 30 s daje więc margines 2,3× na operację, której koszt to startup
interpretera plus `compute_manifest()` (rejestr zadań to 1,9–2,9 s i 57 MB RSS,
reszta to hashowanie 1786 zadań). Przy równoległym teście każdy worker startuje
taki interpreter w tym samym momencie i dokłada konkurencję o cache/CPU, więc
margines znika — a `TimeoutExpired` nie mówi, czy zawiesił się produkt, czy
maszyna. To fałszywy alarm bramki, dokładnie ta klasa, którą wykluczono już w #86.

Zasada: watchdog służy do wykrycia ZAWIESZENIA, nie do regulowania jakości.
Przy szeregowym przebiecie (`PYTEST_XDIST_WORKER_COUNT` nie ustawione) zwraca
dokładnie wartość bazową, więc stary przebieg bramki nie zmienia się o sekundę.
Pod xdistem rośnie liniowo z liczbą workerów — konkurencja o CPU jest właśnie
proporcjonalna do ich liczby.

Świadomie NIE podnoszę wartości bazowej na sztywno: 120 s w przebiegu szeregowym
opóźniłoby wykrycie prawdziwego Zawieszenia o dwie minuty, a nic by nie dało.
"""
from __future__ import annotations

import os


def workers() -> int:
    """Liczba workerów xdist w bieżącym teście (1 poza xdistem)."""
    try:
        return max(1, int(os.environ.get("PYTEST_XDIST_WORKER_COUNT", "1")))
    except ValueError:      # zmienna ustawiona na coś innego niż liczba
        return 1


def zegar(bazowy: float = 30) -> float:
    """Limit czasu podprocesu proporcjonalny do liczby workerów."""
    return bazowy * workers()

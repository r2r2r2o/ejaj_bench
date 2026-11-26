"""test_0812_jobs_jawne_zero_jedynki_wygrywa_z_konfiguracja — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_jobs_jawne_zero_jedynki_wygrywa_z_konfiguracja():
    """Jawne `--jobs 1` musi nadpisać `concurrency` z pliku konfiguracyjnego.

    Regresja: warunek `if args.jobs and args.jobs > 1` sprawiał, że `--jobs 1`
    w ogóle nie było stosowane. Przy `concurrency: 4` w config.yaml użytkownik
    prosił o przebieg sekwencyjny, a dostawał cztery równoległe — ze wszystkimi
    skutkami ubocznymi z B.2g2 (m.in. kasowanie cudzego kontekstu).

    Druga strona tej samej pułapki: `--jobs` miało `default=1`, więc „brak flagi”
    wyglądało identycznie jak `--jobs 1`. Po zmianie domyślna wartość to `None`,
    dzięki czemu brak flagi zostawia konfigurację nietkniętą.
    """
    from localbench.cli import build_parser

    parser = build_parser()
    assert parser.parse_args(["run", "--model", "m"]).jobs is None
    assert parser.parse_args(["run", "--model", "m", "--jobs", "1"]).jobs == 1
    assert parser.parse_args(["run", "--model", "m", "-j", "3"]).jobs == 3

    # odtworzenie logiki z cmd_run
    def ustaw(stan_z_configu: int, jobs):
        c = stan_z_configu
        if jobs is not None:
            c = jobs
        elif c is None:
            c = 1
        return c

    assert ustaw(4, parser.parse_args(["run", "--model", "m", "--jobs", "1"]).jobs) == 1
    assert ustaw(4, parser.parse_args(["run", "--model", "m"]).jobs) == 4
    assert ustaw(1, parser.parse_args(["run", "--model", "m", "-j", "3"]).jobs) == 3


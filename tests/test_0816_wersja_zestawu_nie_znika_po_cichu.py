"""test_0816_wersja_zestawu_nie_znika_po_cichu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wersja_zestawu_nie_znika_po_cichu():
    """Rdzeń wersjonowania musi mieszkać w PAKIECIE, nie w `tools/`.

    Zmierzone: gdy `runner` importował `tools.tasks_version` (katalog bez
    `__init__.py`, niepakietowany), w układzie zainstalowanego pakietu import
    padał z `ModuleNotFoundError: No module named 'tools'`, a `_task_set_version`
    połykała wyjątek i zwracała sam `tasks_version_error`. Plik wynikowy nie
    miał wersji i wyglądał poprawnie — dokładnie ten cichy brak, który całe
    B.2k ma wyeliminować.

    Dwie asercje: (1) import działa z samego pakietu, (2) awaria jest GŁOŚNA.
    """
    import subprocess

    # 1) pakiet importuje się bez katalogu repo na ścieżce (tylko kopia pakietu)
    kod = (
        "import sys; sys.path.insert(0, %r)\n"
        "from localbench.runner import _task_set_version\n"
        "print(_task_set_version().get('tasks_set_label', 'BRAK'))\n"
    ) % os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wynik = subprocess.run([sys.executable, "-c", kod], capture_output=True, text=True,
                           cwd=tempfile.mkdtemp(), timeout=300)
    assert wynik.returncode == 0, wynik.stderr
    assert wynik.stdout.strip().startswith("ts-"), f"brak wersji: {wynik.stdout!r}"

    # 2) gdy modułu brak — ostrzeżenie na stderr, nie cisza.
    #    Sprawdzamy to na ŻYWYM kodzie: symulujemy awarię przez podstawienie
    #    zepsutego modułu i patrzymy, czy cokolwiek trafi na stderr.
    import io
    import contextlib

    import localbench.runner as runner_mod

    zrodlo = open(runner_mod.__file__, encoding="utf-8").read()
    assert "nie policzono wersji zestawu pytań" in zrodlo, "brak ostrzeżenia w runner.py"
    assert "from tools.tasks_version import" not in zrodlo, "runner zależy od niepakietowanego tools/"

    sys.modules["localbench.tasks_version"] = None          # import padnie
    buf = io.StringIO()
    try:
        with contextlib.redirect_stderr(buf):
            v = runner_mod._task_set_version()
    finally:
        del sys.modules["localbench.tasks_version"]
        import importlib
        importlib.reload(runner_mod)

    assert v.get("tasks_version_error"), "awaria nieoznaczona w meta"
    assert "UWAGA" in buf.getvalue(), "awaria wersjonowania przeszła bez słowa"


"""test_0954_87_gates_sh_jest_poprawny_i_szeregowy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_gates_sh_jest_poprawny_i_szeregowy():
    """Bramka nie może sama produkować fałszywych TIMEOUT-ów (casus #86)."""
    import subprocess
    root = _87_korzen()
    skrypt = (root / "tools" / "gates.sh").read_text(encoding="utf-8")
    assert subprocess.run(["bash", "-n", "tools/gates.sh"], cwd=root,
                          capture_output=True).returncode == 0
    assert "--quick" in skrypt and "not toolchain" in skrypt
    assert "audit_answers.py" in skrypt and "validate_tasks.py" in skrypt
    assert "SZEREGOWO" in skrypt
    # Żadne ciężkie wywołanie nie może iść w tle (`... &`).
    for linia in skrypt.splitlines():
        if any(x in linia for x in ("pytest", "validate_tasks.py",
                                    "audit_answers.py", "localbench.cli")):
            assert not linia.rstrip().endswith("&"), f"równoległa bramka: {linia}"


def test_87_tryb_rownolegly_nie_omija_globalnego_slotu_workera():
    """Obejście „szeregowości" musi mieć sufit, inaczej bramka kłamie (#86 powraca).

    Poprzedni test sprawdza tekst i przechodzi, nawet gdy `--parallel` istnieje:
    szuka napisu `SZEREGOWO`, który zostaje w gałęzi `else`. Sama obecność trybu
    równoległego nie jest problemem — problemem jest tryb bez limitu i bez
    powiązania z pulą zasobów. Zmierzone 2026-12-10: `-n 4` przy JEDNYM zamku
    dawało rc=1 (`brak wolnego slotu workera`), a sześć testów oceniających
    spowalniało 2,3–5,0×, bo stało w kolejce.
    """
    root = _87_korzen()
    skrypt = (root / "tools" / "gates.sh").read_text(encoding="utf-8")
    assert "--parallel" in skrypt, "sprzęgło równoległe zniknęło bez aktualizacji testu"
    assert "-gt 4" in skrypt, "sufit --parallel zmienił się bez ponownego pomiaru"
    assert "slot" in skrypt.lower(), "sufit bez wskazania przyczyny (slot workera)"
    # Kluczowe powiązanie: liczba workerów musi iść w parze z pulą slotów.
    # RLIMIT_NPROC robota jest rozliczany na całe UID, więc `N` workerów bez
    # `LOCALBENCH_WORKER_SLOTS=N` to kolejka i `EAGAIN` w środku oceny.
    assert "LOCALBENCH_WORKER_SLOTS" in skrypt, (
        "bramka równoległa bez powiązania z pulą slotów workera izolowanego")
    assert '"$PARALEL"' in skrypt or "'$PARALEL'" in skrypt, (
        "pula slotów nie jest pobierana z liczby workerów")


"""P0 (2026-11-26): `gates.sh` nie może już akceptować `rc=1` audytu.

Dawniej krok 6 traktował niepusty `bad` jako „OCZEKIWANY", więc znane ~94%
zadań przyjmujących zaprzeczenie dawało ZIELONY build. Teraz bramka parsuje
`AUDIT_METRICS` i wymaga twardych progów.
"""
from __future__ import annotations

import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
GATES = ROOT / "tools" / "gates.sh"


def test_p0_gates_sh_jest_poprawny_skladniowo():
    assert subprocess.run(["bash", "-n", "tools/gates.sh"], cwd=ROOT,
                          capture_output=True).returncode == 0


def test_p0_gates_sh_wymaga_twardych_progow_audytu():
    tresc = GATES.read_text(encoding="utf-8")
    assert "rc=1 przy niepustym bad jest OCZEKIWANY" not in tresc
    assert "AUDIT_METRICS:" in tresc
    assert "zaprzeczenie_pct" in tresc
    assert "keyword_dump_mean" in tresc
    assert "< 5" in tresc and "< 0.34" in tresc
    assert '"$RC" -eq 0' in tresc, "audyt musi wymagać rc=0, nie rc=1"


def test_p0_gates_sh_odroznia_infre_od_regresji():
    tresc = GATES.read_text(encoding="utf-8")
    assert "INFRA_POMINIECIA" in tresc
    assert "INFRASTRUKTURA=$INFRA (pominięte: brak narzędzia)" in tresc

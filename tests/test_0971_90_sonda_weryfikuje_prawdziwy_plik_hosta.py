"""test_0971_90_sonda_weryfikuje_prawdziwy_plik_hosta — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_90_sonda_weryfikuje_prawdziwy_plik_hosta():
    """Sonda nie moze opierac sie na samym `unshare` + pustym /home."""
    import pathlib
    from localbench import sandbox
    iz = sandbox.host_isolation()
    assert iz["isolated"] is True and iz["verified"] is True
    assert iz["network_blocked"] is True
    assert iz["host_sentinel_hidden"] is True, iz
    assert iz["host_sentinel_intact"] is True, iz
    # Plik-świadek musi zniknąć po sondzie (nie zostawiamy śmieci w pakiecie).
    katalog = pathlib.Path(sandbox.__file__).parent
    assert not list(katalog.glob("lb-host-sentinel-*"))
    st = sandbox.sandbox_status()
    assert st["host_sentinel_verified"] is True
    assert st["exec_allowed"] is True and st["exec_mode"] == "isolated"
    assert st["host_security"] is True and st["unsafe_override"] is False
    assert "zweryfikowana" in st["honest_note"]
    pol = sandbox.exec_policy()
    assert pol["isolated"] and pol["exec_allowed"] and pol["mode"] == "isolated"
    assert sandbox.require_host_isolation() is None


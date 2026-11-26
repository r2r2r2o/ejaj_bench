"""test_0672_przygotuj_narzedzia_detects_tools_dir — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_przygotuj_narzedzia_detects_tools_dir(tmp_path, monkeypatch):
    """Skrypt przygotowania narzędzi musi widzieć to, co pobrał do `tools/`.

    Na Windowsie benchmark działa od razu po pobraniu, bez restartu konsoli:
    `native._which` i `native_ext._which` szukają w `tools/`, nie tylko w PATH.
    """
    import importlib.util
    import sys

    sciezka = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                           "tools", "przygotuj_narzedzia.py")
    spec = importlib.util.spec_from_file_location("pn_test", sciezka)
    pn = importlib.util.module_from_spec(spec)
    sys.modules["pn_test"] = pn
    spec.loader.exec_module(pn)

    # katalog tymczasowy udaje tools/ z rozpakowanym node.exe
    (tmp_path / "node").mkdir()
    (tmp_path / "node" / "node.exe").write_text("x")
    monkeypatch.setattr(pn, "TOOLS", str(tmp_path))
    monkeypatch.setattr(pn.platform, "system", lambda: "Windows")
    assert pn.stan_lokalny()["node"] == str(tmp_path / "node" / "node.exe")

    # na Linuksie ten sam plik .exe nie jest liczony jako lokalny node
    monkeypatch.setattr(pn.platform, "system", lambda: "Linux")
    assert pn.stan_lokalny()["node"] is None


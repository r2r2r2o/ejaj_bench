"""test_0882_wszystkie_podkomendy_odrzucaja_zly_settings — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wszystkie_podkomendy_odrzucaja_zly_settings(tmp_path):
    """Zły `settings.yaml` → „BŁĄD konfiguracji" + rc=2 w KAŻDEJ podkomendzie.

    Wada #32 (zmierzona): `run` miało ochronę `try/except ConfigError`, ale
    `doctor` i `autobench` nie — zły `settings.yaml` (np. `timeout_s: 'abc'`)
    kończył się surowym tracebackiem i `rc=1` dokładnie w komendach, których
    zadaniem jest diagnoza konfiguracji.

    `list` nie czyta `settings.yaml` wcale (tylko `models.yaml`), więc tam rc=0
    jest poprawne — i to też jest sprawdzane, bo „naprawa" przez wymuszenie
    błędu wszędzie byłaby regresją.
    """
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    zly = tmp_path / "s.yaml"
    zly.write_text("timeout_s: 'abc'\n", encoding="utf-8")

    def _run(*argv):
        return subprocess.run([sys.executable, "-m", "localbench", *argv,
                               "--settings-file", str(zly)],
                              capture_output=True, text=True, cwd=root)

    for argv in (["doctor"],
                 ["autobench", "--models-dir", str(tmp_path), "--dry-run"],
                 ["run", "--dry-run", "--layers", "speed"]):
        r = _run(*argv)
        assert r.returncode == 2, f"{argv[0]}: rc={r.returncode}\n{r.stderr[-500:]}"
        assert "Traceback" not in r.stderr, f"{argv[0]}:\n{r.stderr[-500:]}"
        assert "BŁĄD konfiguracji" in r.stdout, r.stdout[:300]
        assert "timeout_s" in r.stdout, r.stdout[:300]

    # `list` nie czyta settings.yaml — nie może zacząć padać
    r = _run("list")
    assert r.returncode == 0, r.stderr[-300:]
    assert "Plik modeli" in r.stdout, r.stdout[:200]


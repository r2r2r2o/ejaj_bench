"""test_0955_87_manifest_zestawu_jest_wersjonowany_nie_w_ignorowanym_results — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_manifest_zestawu_jest_wersjonowany_nie_w_ignorowanym_results():
    """CI musi mieć z czym porównać `compute_manifest()` po świeżym checkoutcie.

    `results/` jest w `.gitignore` (historyczne artefakty wynikowe), więc
    `results/tasks-manifest.json` nie istniałby w repozytorium, a
    `tools/gates.sh` krok 4 dostałby `FileNotFoundError`. Manifest ZESTAWU to
    część kodu, nie wynik pomiaru — #87 przenosi go do `manifest/`.
    """
    import json as _json
    from localbench.tasks_version import compute_manifest
    root = _87_korzen()
    ignorowane = [ln.strip() for ln in (root / ".gitignore").read_text(
        encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")]
    assert not any(x.rstrip("/") in ("manifest", "manifest/tasks-manifest.json")
                   for x in ignorowane)
    kanoniczny = root / "manifest" / "tasks-manifest.json"
    assert kanoniczny.exists()
    m, z = compute_manifest(), _json.loads(kanoniczny.read_text(encoding="utf-8"))
    assert all(m[k] == z[k] for k in
               ("set_label", "content_hash", "rubric_hash", "task_count"))
    assert z["task_count"] == 1786
    # Otoczka CLI domyślnie pisze do ścieżki wersjonowanej.
    kli = (root / "tools" / "tasks_version.py").read_text(encoding="utf-8")
    assert 'os.path.join("manifest", "tasks-manifest.json")' in kli
    bramka = (root / "tools" / "gates.sh").read_text(encoding="utf-8")
    assert "manifest/tasks-manifest.json" in bramka


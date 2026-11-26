"""test_0953_87_models_demo_nie_jest_ignorowany_i_ci_ma_trzy_joby — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
from localbench.config import load_models
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _87_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_87_models_demo_nie_jest_ignorowany_i_ci_ma_trzy_joby():
    """Reproducible environment: fixture wymagany przez testy MUSI być w repo."""
    import yaml
    root = _87_korzen()
    ignorowane = [ln.strip() for ln in (root / ".gitignore").read_text(
        encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")]
    assert "models.demo.yaml" not in ignorowane, \
        "models.demo.yaml wrócił do .gitignore — świeży checkout CI dostanie ConfigError"
    assert (root / "models.demo.yaml").exists()
    from localbench.config import load_models
    assert load_models(str(root / "models.demo.yaml"))

    wf = yaml.safe_load((root / ".github" / "workflows" / "ci.yml").read_text(
        encoding="utf-8"))
    assert set(wf["jobs"]) == {"quick", "packaging", "full"}, set(wf["jobs"])
    assert set(wf["jobs"]["full"]["needs"]) == {"quick", "packaging"}
    kroki = str(wf["jobs"]["full"]["steps"])
    assert "npm ci" in kroki, "CI nie odtwarza PGlite"
    assert "tools/gates.sh" in kroki
    assert "tools/gates.sh --quick" in str(wf["jobs"]["quick"]["steps"])


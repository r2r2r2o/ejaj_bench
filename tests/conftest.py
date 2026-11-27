"""Konfiguracja pytest: markery są JAWNE, w pliku testu (P0, 2026-11-26).

Dawniej ten plik dokładał `pytest.mark.toolchain` i `pytest.mark.slow` w
`pytest_collection_modifyitems()` na podstawie PREFIKSÓW NAZW testów. To było
kruche: nazwa `test_0194_*` czy `test_exact_payload[...]` nie pasowała do
żadnego prefiksu, więc testy wymagające PGlite/rg trafiały do „platform-
independent" bramki quick i wywracały ją na świeżym runnerze.

Teraz każdy plik sam deklaruje swoje wymagania:

    import pytest
    pytestmark = pytest.mark.toolchain          # jeden marker
    pytestmark = [pytest.mark.toolchain,
                  pytest.mark.skipif(...)]       # kilka markerów

`pytest -m "not toolchain" -q` odselekcjonowuje dokładnie te pliki, które
wymagają opcjonalnego toolchainu — bez zgadywania po nazwie. Markery są też
zarejestrowane w `pyproject.toml` (`[tool.pytest.ini_options]`); rejestracja
poniżej jest zabezpieczeniem przy innym rootdir.

Brak heurystyki jest celowy: dopisanie nowego testu z toolchainem wymaga
jednej jawnej linii w tymże pliku, a nie edycji listy prefiksów w conftestcie.
"""
from __future__ import annotations

from pathlib import Path

import pytest


def pytest_addoption(parser):
    parser.addoption(
        '--require-audit-artifacts', action='store_true',
        help='fail archive-only checks when a required local docs/audyty artifact is missing',
    )


@pytest.fixture
def audit_artifact(request):
    """Archiwalne artefakty są opcjonalne; fixture'y regresji są w tests/."""
    directory = Path(__file__).resolve().parents[1] / 'docs' / 'audyty'

    def locate(name):
        path = directory / name
        if not path.is_file():
            reason = f'brak lokalnego artefaktu audytu: docs/audyty/{name}'
            if request.config.getoption('--require-audit-artifacts'):
                pytest.fail(reason)
            pytest.skip(reason)
        return path

    return locate


def pytest_configure(config):
    # Duplikat wpisów z pyproject.toml jest nieszkodliwy; dzięki temu markery
    # działają także przy `pytest /tmp/kopia/tests` z innym rootdir.
    config.addinivalue_line(
        "markers", "toolchain: wymaga opcjonalnego toolchainu (C/C++/Java/Kotlin/Node/PGlite/rg)")
    config.addinivalue_line("markers", "slow: trwa ponad ~30 s")


# ŚWIADOMIE BRAK `pytest_collection_modifyitems`: conftest nie dokłada już
# żadnych markerów. Regresję (test bez jawnego markera, który odpala toolchain)
# wyłapuje `tests/test_p0_markery_sa_jawne.py` oraz sama bramka quick.

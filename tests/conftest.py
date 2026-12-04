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

import json
import os
from pathlib import Path

import pytest

from fixture_paths import TEST_DATA

# v3 jest DOMYŚLNIE włączona w produkcji (dwukanałowo + samoocena), ale
# archiwalne 4713 testów nie może robić 3 dodatkowych wywołań modelu na zadanie.
# Nowe testy v3 włączają warstwę jawnie przez monkeypatch.setenv(...).
os.environ.setdefault("LOCALBENCH_V3", "0")
# xdist creates several interpreters. Numerical imports in those interpreters
# must not start a host-sized pool and consume the graders' shared UID budget.
for _threads in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_threads] = "1"


def pytest_addoption(parser):
    parser.addoption(
        '--require-audit-artifacts', action='store_true',
        help='fail archive-only checks when a required local docs/audyty artifact is missing',
    )


@pytest.fixture
def audit_artifact(request):
    """Archiwalne artefakty są opcjonalne; dane regresji są w JSONdata/."""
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


@pytest.fixture(scope="session")
def old_review_answers():
    """Dawne wzorce odpowiedzi używane jako negatywne przypadki regresji."""
    source = TEST_DATA / 'przed_integracja_wzorce.json'
    return json.loads(source.read_text(encoding='utf-8'))


@pytest.fixture(scope="session")
def v3_notes_documents(tmp_path_factory):
    """Syntetyczne dane zgodne kształtem; nie są pomiarem trudności."""
    from localbench.tasks import TASKS
    from tools.v3_migracja import ROOT, _moduly

    notes = tmp_path_factory.mktemp("v3-notes")
    keys = [t.key for t in TASKS]
    paths = [p.relative_to(ROOT).as_posix() for p in _moduly()]
    difficulty = {
        "meta": {"mapowanie": {"progi": [0.17, 0.33, 0.5, 0.67, 0.83]},
                 "statystyki": {"srednia": 0.39}},
        "trudnosc_float": dict.fromkeys(keys, 0.39),
        "tasks": dict.fromkeys(keys, {"trudnosc_float": 0.39, "proponowany_level": 3,
                                      "proponowana_litera": "M", "przedzial": "[0.33,0.50)"}),
    }
    for name, value in (("kolejka.json", {"paths": paths, "count": len(paths)}),
                        ("ocena_trudnosci.json", difficulty)):
        (notes / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    (notes / "ocena_trudnosci.csv").write_text("key;trudnosc_float\nfikcyjny;0.39\n", encoding="utf-8")
    return notes


@pytest.fixture
def v3_notes(monkeypatch, v3_notes_documents):
    from tools import v3_audyt

    monkeypatch.setattr(v3_audyt, "NOTES", v3_notes_documents)


@pytest.fixture
def symlink_or_skip():
    def create(link, target):
        try:
            link.symlink_to(target)
        except NotImplementedError:
            pytest.skip("platforma nie obsługuje symlinków")
        except OSError as exc:
            if getattr(exc, "winerror", None) != 1314:
                raise
            pytest.skip("bieżące konto Windows nie może tworzyć symlinków")
    return create


def pytest_configure(config):
    # Duplikat wpisów z pyproject.toml jest nieszkodliwy; dzięki temu markery
    # działają także przy `pytest /tmp/kopia/tests` z innym rootdir.
    config.addinivalue_line(
        "markers", "toolchain: wymaga opcjonalnego toolchainu (C/C++/Java/Kotlin/Node/PGlite/rg)")
    config.addinivalue_line("markers", "slow: trwa ponad ~30 s")


# ŚWIADOMIE BRAK `pytest_collection_modifyitems`: conftest nie dokłada już
# żadnych markerów. Regresję (test bez jawnego markera, który odpala toolchain)
# wyłapuje `tests/test_p0_markery_sa_jawne.py` oraz sama bramka quick.

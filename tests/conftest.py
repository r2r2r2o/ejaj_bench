"""Klasyfikacja testów do CI (#87, P2 z oceny zewnętrznej).

Ocena: „separate platform-independent and optional-toolchain tests". Pełna
bramka `pytest tests -q` trwa ~14 min i odpala m.in. C/C++/Java, Kotlin, Node
i PGlite. Na maszynie bez tych narzędzi część testów albo odpada przez
`INFRASTRUKTURA`, albo (co gorsza) dostaje TIMEOUT przez przeciążenie CPU —
tak jak w #86, gdy bramki uruchomiono równolegle z pytestem.

Rozwiązanie: **markery, nie zmiana zachowania**. Ten plik wyłącznie DOKŁADA
metadane do wybranych testów. Domyślny przebieg nadal wykonuje WSZYSTKO i daje
dokładnie tę samą liczbę testów co przed #87. CI może natomiast uruchomić
szybką, platform-independent bramkę:

    pytest -m "not toolchain" -q

Markery są też zarejestrowane w `pyproject.toml` (`[tool.pytest.ini_options]`),
żeby `-m` nie rzucało `PytestUnknownMarkWarning`. Rejestracja tutaj jest
zabezpieczeniem na wypadek uruchomienia pytestu z innego rootdir.

Listy są JAWNE, nie heurystyczne: dodanie wzorca to decyzja recenzenta, nie
zgadywanie po imporcie wewnątrz funkcji testowej.
"""
from __future__ import annotations

from pathlib import Path

import pytest

# Testy, które faktycznie uruchamiają opcjonalny toolchain albo sprawdzają
# jego obecność. `test_reference_answers_score_high` jest tu celowo: przechodzi
# po kolei 1786 zadań, w tym 8 zadań `postgres` na PGlite — to on dostał
# `TIMEOUT po 60s` w #86 przy przeciążeniu CPU.
TOOLCHAIN_PREFIXES = (
    "test_native_",
    "test_kotlin_",
    "test_postgres_",
    "test_c_cpp_",
    "test_javascript_dziala_w_node",
    "test_kompilacja_c_cpp_statyczna_na_windows",
    "test_run_dodaje_katalog_kompilatora_do_path",
    "test_doctor_nie_ukrywa_awarii_diagnostyki_kompilatorow",
    "test_etap26_koszt_zadania_odroznia_toolchain",
    "test_pandas_tasks_have_data_files",
    "test_reference_answers_score_high",
    "test_narzedzia",
)

# Długie, ale w pełni platform-independent — CI może je puścić w osobnym jobie.
SLOW_NAMES = frozenset({
    "test_reference_answers_score_high",
    "test_tryb_rownolegly_loguje_na_biezaco",
    "test_86_runspec_jest_niezmienny_i_hash_rozroznia_kazdy_wymiar_pomiaru",
})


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
        "markers", "toolchain: wymaga opcjonalnego toolchainu (C/C++/Java/Kotlin/Node/PGlite)")
    config.addinivalue_line("markers", "slow: trwa ponad ~30 s")


def pytest_collection_modifyitems(items):
    for item in items:
        nazwa = item.name
        if (nazwa.startswith(TOOLCHAIN_PREFIXES)
                or "test_narzedzia.py" in item.nodeid):
            item.add_marker(pytest.mark.toolchain)
        if nazwa in SLOW_NAMES:
            item.add_marker(pytest.mark.slow)

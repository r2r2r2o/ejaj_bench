"""P0 (2026-11-26): markery toolchain są jawne w plikach, nie w conftescie.

Gdy conftest dokładał markery po prefiksach nazw, testy `test_exact_payload[...]`
czy `test_0194_*` trafiały do bramki „platform-independent" i wywracały ją na
świeżym runnerze bez PGlite/rg. Ten test pilnuje, żeby heurystyka nie wróciła.
"""
from __future__ import annotations

import pathlib
import tomllib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent

JAWNE_TOOLCHAIN = [
    "test_0607_reference_answers_score_high.py",
    "test_0653_native_toolchain_runs_real_code.py",
    "test_0685_no_task_scored_by_its_own_prompt.py",
    "test_0756_wszystkie_wzorce_przechodza_wlasna_ocene.py",
    "test_0758_kazde_zadanie_ma_wzorzec_lub_test.py",
    "test_0848_przepisana_dyrektywa_jezykowa_nie_daje_punktu.py",
    "test_1040_exact_payload.py",
    "test_1230_0194_duplicate_client_names_group_by_client.py",
    "test_1231_0196_postgres_aliases_and_integer_type.py",
    "test_1233_0195_series_executed_not_just_comments_or_dead_cte.py",
]


def test_p0_conftest_nie_doklada_markerow_po_prefiksach():
    tresc = (ROOT / "tests" / "conftest.py").read_text(encoding="utf-8")
    assert "TOOLCHAIN_PREFIXES" not in tresc
    assert "SLOW_NAMES" not in tresc
    assert "def pytest_collection_modifyitems" not in tresc, \
        "conftest znów zgaduje markery po nazwie testu"
    # Rejestracja markerów (bez dokładania ich do konkretnych testów) zostaje.
    assert "addinivalue_line" in tresc


def test_p0_markery_zarejestrowane_w_pyproject():
    d = tomllib.load((ROOT / "pyproject.toml").open("rb"))
    assert "ini_options" in d["tool"]["pytest"]
    assert "ini_options" in str(d["tool"]["pytest"])


@pytest.mark.parametrize("nazwa", JAWNE_TOOLCHAIN)
def test_p0_plik_toolchain_deklaruje_marker_sam(nazwa):
    tresc = (ROOT / "tests" / nazwa).read_text(encoding="utf-8")
    assert "pytest.mark.toolchain" in tresc, f"{nazwa} nie ma jawnego markera"
    assert "import pytest" in tresc, f"{nazwa} nie importuje pytest"


def test_p0_slow_rowniez_jest_jawny():
    for nazwa in ("test_0607_reference_answers_score_high.py",
                  "test_0800_tryb_rownolegly_loguje_na_biezaco.py",
                  "test_0941_86_runspec_jest_niezmienny_i_hash_rozroznia_kazdy_wymiar_pomiaru.py"):
        assert "pytest.mark.slow" in (ROOT / "tests" / nazwa).read_text(encoding="utf-8")

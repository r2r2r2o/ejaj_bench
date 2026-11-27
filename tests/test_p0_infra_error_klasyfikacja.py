"""P0 (2026-11-26): brak narzędzia ≠ błąd ewaluatora.

`tools/validate_tasks.py` i `tools/audit_answers.py` korzystają z
`localbench.infra.is_infra_error`. Jeśli klasyfikacja się rozjedzie, bramka
albo znów położy się na brakującym `kotlinc`, albo zacznie UKRYWAĆ prawdziwe
regresje kodu jako „INFRASTRUKTURA".
"""
from __future__ import annotations

from localbench.client import LLMError
from localbench.infra import infra_reason, is_infra_error
from localbench.native import ToolchainMissing


def test_p0_brak_narzedzia_jest_pominieciem():
    assert is_infra_error(LLMError("INFRASTRUKTURA: brak kotlinc (tools/kotlinc) lub java w PATH"))
    assert is_infra_error(LLMError(
        "INFRASTRUKTURA: rg niedostępne w workerze: skrypt się nie wykonał (EXIT=127)"))
    assert is_infra_error(LLMError(
        "INFRASTRUKTURA: brak node, runnera lub paczki PGlite (tools/pg)"))
    assert is_infra_error(LLMError(
        "INFRASTRUKTURA: błąd ewaluatora: ModuleNotFoundError: No module named 'hcl2'"))
    assert is_infra_error(LLMError(
        "INFRASTRUKTURA: POMINIĘTO: INFRASTRUKTURA — brak zweryfikowanej izolacji hosta"))
    assert is_infra_error(ToolchainMissing("brak gcc"))
    assert "kotlinc" in infra_reason(LLMError("INFRASTRUKTURA: brak kotlinc"))


def test_p0_prawdziwy_blad_kodu_nie_jest_pominieciem():
    assert not is_infra_error(LLMError("INFRASTRUKTURA: błąd ewaluatora: KeyError: 'klucz'"))
    assert not is_infra_error(LLMError("INFRASTRUKTURA: błąd ewaluatora: TypeError: bad type"))
    assert not is_infra_error(KeyError("klucz"))
    assert not is_infra_error(RuntimeError("zwykły błąd"))


def test_p0_safe_evaluate_pomija_infra_i_raportuje_crash(monkeypatch):
    import tools.validate_tasks as vt

    def brak(_t, _a):
        raise LLMError("INFRASTRUKTURA: brak kotlinc")

    def crash(_t, _a):
        raise LLMError("INFRASTRUKTURA: błąd ewaluatora: KeyError: 'x'")

    monkeypatch.setattr(vt, "_evaluate", brak)
    assert vt.safe_evaluate(object(), "odp") is None

    monkeypatch.setattr(vt, "_evaluate", crash)
    assert "EVALUATOR CRASH" in vt.safe_evaluate(object(), "odp")

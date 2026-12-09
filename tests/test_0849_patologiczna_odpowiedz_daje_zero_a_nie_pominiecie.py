"""test_0849_patologiczna_odpowiedz_daje_zero_a_nie_pominiecie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_patologiczna_odpowiedz_daje_zero_a_nie_pominiecie():
    """Odpowiedź, która wywala ewaluator, to ZŁA ODPOWIEDŹ — nie brak narzędzia.

    Wada zmierzona: `basic-regex-cyfry` na odpowiedzi „(”×900 wyrzucał
    `RecursionError` z parsera CPythona. `_evaluate` opakowywał KAŻDY wyjątek
    ewaluatora w `INFRASTRUKTURA: błąd ewaluatora: …`, więc rekord dostawał
    `error=True` + `_infra="toolchain"` i **wypadał z mianownika**. Model, który
    sypie nawiasami zamiast wzorca, dostawał zadanie nieocenione — czyli karę
    mniejszą niż model, który odpowiada źle ale „ładnie”.

    Rozróżnienie: `RecursionError`/`MemoryError` wywołuje ODPOWIEDŹ (setki grup
    w regexie, monstrualny JSON) → 0,00 i wchodzi do mianownika. Wyjątek oceny to
    NIE zero: wychodzi jako `LLMError` i zostaje poza mianownikiem. Po #90 nie
    jest przy tym automatycznie „brakiem narzędzia” — infra wymaga markerów z
    `localbench/infra.py`, więc realna awaria narzędzia daje POMINIĘTO, a goły
    błąd rubryki pozostaje widoczny jako regresja oceny (por. `test_0813`).
    """
    from localbench.quality import _count_infra, _evaluate
    from localbench.tasks import Task, get_task

    t = get_task("basic-regex-cyfry")

    # 1) realna odpowiedź modelu: setki nawiasów
    for n in (200, 900):
        ocena, detal = _evaluate(t, "(" * n, cs_compile=False)
        assert ocena == 0.0, f"{n} nawiasów dało {ocena:.2f}"
        assert "POMINIĘTO" not in detal, f"{n} nawiasów: {detal}"

    # 2) każdy ewaluator, który rzuca RecursionError → 0,00 (nie wyjątek)
    def _wybuch_rec(txt, _r=""):
        raise RecursionError("maximum recursion depth exceeded")

    def _wybuch_mem(txt, _r=""):
        raise MemoryError("out of memory")

    for wybuch in (_wybuch_rec, _wybuch_mem):
        zad = Task(key="test-patologia", domain="test", level=1, lang="pl", title="t",
                   prompt="p", max_tokens=10, evaluator=wybuch)
        ocena, detal = _evaluate(zad, "cokolwiek", cs_compile=False)
        assert ocena == 0.0, f"{wybuch.__name__}: {ocena}"
        assert "POMINIĘTO" not in detal, detal

    # 3) dwa różne przypadki awarii wewnątrz oceny — świadomie różnie klasyfikowane
    #
    # 3a) realna awaria narzędzia/workera → INFRASTRUKTURA, wypada z mianownika.
    def _wybuch_narzedzie(txt, _r=""):
        from localbench.native_ext import ToolchainMissing
        raise ToolchainMissing("brak node w PATH (wymagany do uruchomienia testów JS)")

    zad_n = Task(key="test-narzedzie", domain="test", level=1, lang="pl", title="t",
                 prompt="p", max_tokens=10, evaluator=_wybuch_narzedzie)
    try:
        _evaluate(zad_n, "cokolwiek", cs_compile=False)
    except Exception as exc:      # GradingInfrastructure (LLMError)
        assert "INFRASTRUKTURA" in str(exc), str(exc)
        rekord = {"error": True, "detail": f"POMINIĘTO: {exc}"}
        assert _count_infra([rekord], "toolchain") == 1, "brak narzędzia ma być POMINIĘTY"
    else:
        raise AssertionError("brak narzędzia musi zostać zgłoszony jako INFRASTRUKTURA")

    # 3b) goły wyjątek rubryki NIE jest automatycznie brakiem narzędzia. Po #90
    #     (`localbench/infra.py`: „samo `INFRASTRUKTURA: błąd ewaluatora: KeyError`
    #     to REGRESJA, nie pominięcie”) nie zgadujemy po komunikacie — por.
    #     `test_0813_blad_ewaluatora_to_pominiecie_nie_zero_modelu`, które dla tej
    #     samej wiadomości `preexec_fn...` wprost oczekiu `not is_infra_error`.
    #     Nadal jednak: to wyjątek z `error=True` (poza mianownikiem), a nie ciche
    #     zero modelu, więc pierwotna intencja tego testu jest zachowana.
    import pytest

    from localbench.infra import is_infra_error

    def _wybuch_harness(txt, _r=""):
        raise RuntimeError("preexec_fn is not supported on Windows platforms")

    zad = Task(key="test-harness", domain="test", level=1, lang="pl", title="t",
               prompt="p", max_tokens=10, evaluator=_wybuch_harness)
    with pytest.raises(Exception, match="błąd ewaluatora") as excinfo:
        _evaluate(zad, "cokolwiek", cs_compile=False)
    assert not is_infra_error(excinfo.value), "sama wiadomość nie czyni błędu infra"
    assert _count_infra([{"error": True, "detail": f"BŁĄD GRADERA: {excinfo.value}"}],
                        "toolchain") == 0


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
    w regexie, monstrualny JSON) → 0,00 i wchodzi do mianownika. `RuntimeError`
    z harnessu (`preexec_fn is not supported on Windows`) to nadal infrastruktura
    → POMINIĘTO, bo to nie wina modelu.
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
        zad = Task(key="test-patologia", domain="test", difficulty=1, lang="pl", title="t",
                   prompt="p", max_tokens=10, evaluator=wybuch)
        ocena, detal = _evaluate(zad, "cokolwiek", cs_compile=False)
        assert ocena == 0.0, f"{wybuch.__name__}: {ocena}"
        assert "POMINIĘTO" not in detal, detal

    # 3) błąd HARNESSU nadal jest pominięciem, nie zerem
    def _wybuch_harness(txt, _r=""):
        raise RuntimeError("preexec_fn is not supported on Windows platforms")

    zad = Task(key="test-harness", domain="test", difficulty=1, lang="pl", title="t",
               prompt="p", max_tokens=10, evaluator=_wybuch_harness)
    try:
        _evaluate(zad, "cokolwiek", cs_compile=False)
    except Exception as exc:      # LLMError
        assert "INFRASTRUKTURA" in str(exc), str(exc)
        rekord = {"error": True, "detail": f"POMINIĘTO: {exc}"}
        assert _count_infra([rekord], "toolchain") == 1, "błąd harnessu ma być POMINIĘTY"
    else:
        raise AssertionError("błąd harnessu musi zostać zgłoszony jako INFRASTRUKTURA")


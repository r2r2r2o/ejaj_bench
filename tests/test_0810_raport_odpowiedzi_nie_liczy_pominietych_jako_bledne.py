"""test_0810_raport_odpowiedzi_nie_liczy_pominietych_jako_bledne — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_odpowiedzi_nie_liczy_pominietych_jako_bledne():
    """Zadanie pominięte (brak narzędzia) to nie „odpowiedź błędna”.

    Regresja: `_verdict(score)` dostawało tylko ocenę, więc zadanie
    „POMINIĘTO: INFRASTRUKTURA: brak node w PATH” dostawało **❌ błędna** —
    identycznie jak odpowiedź, w której model napisał głupotę. W przebiegu
    20261112-045256 dotyczyło to 3 zadań `js-*`. To ten sam fałszywy zer,
    który audyt miał wyeliminować, tylko w innym raporcie.
    """
    from localbench.answers_report import _verdict

    pominiete = {"score": 0.0, "detail": "POMINIĘTO: INFRASTRUKTURA: brak node w PATH"}
    blad_serwera = {"score": 0.0, "error": True, "detail": "BLAD: HTTP 500"}
    oblane = {"score": 0.0, "detail": "brak: Canberra"}

    assert _verdict(0.0, pominiete).startswith("⏭️")
    assert _verdict(0.0, blad_serwera).startswith("⚠️")
    assert _verdict(0.0, oblane).startswith("❌")

    # tabela zbiorcza: pominięte pokazuje „—”, nie „0.00”
    from localbench.answers_report import build_rows
    import tempfile as _tmp

    wyniki = {"models": [{"name": "m", "quality": {"tasks": [
        dict(pominiete, key="js-flatten", domain="js", title="t", difficulty="E"),
        dict(oblane, key="wiedza-stolice", domain="wiedza", title="t", difficulty="B"),
    ]}, "swe": {}}]}
    rows = build_rows(wyniki)
    po_kluczu = {r["test"]: r for r in rows}
    assert po_kluczu["js-flatten"]["verdict"].startswith("⏭️")
    assert po_kluczu["wiedza-stolice"]["verdict"].startswith("❌")

    from localbench.answers_report import write_details
    with _tmp.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "r.md")
        write_details(wyniki, out, only_wrong=True)
        with open(out, encoding="utf-8") as fh:
            tresc = fh.read()
    # sekcja szczegółowa pominiętego NIE może być w raporcie „tylko błędne”
    assert "### `js-flatten`" not in tresc, "pominięte trafiło do raportu błędów"
    assert "### `wiedza-stolice`" in tresc, "realnie oblane zniknęło z raportu"


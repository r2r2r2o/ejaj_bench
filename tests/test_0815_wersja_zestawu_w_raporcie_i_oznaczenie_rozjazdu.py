"""test_0815_wersja_zestawu_w_raporcie_i_oznaczenie_rozjazdu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wersja_zestawu_w_raporcie_i_oznaczenie_rozjazdu():
    """Wersja zestawu musi być WIDOCZNA — w JSON, w raporcie i po scaleniu.

    `resume` i `merge` biorą `meta` z pliku bazowego. Bez odświeżenia scalony
    wynik twierdziłby, że zmierzono go zestawem, którego już nie ma — a to
    najgorszy rodzaj cichej nieprawdy, bo wygląda na poprawną metadaną.
    """
    from localbench.cli import _odswiez_wersje_zestawu
    from localbench.report import write_markdown

    # 1) raport pokazuje wersję, gdy jest
    doc = {"meta": {"tasks_set_label": "ts-abcdef123456", "tasks_count": 1786,
                    "tasks_content_hash": "aaaa1111bbbb", "tasks_rubric_hash": "cccc2222dddd"},
           "models": [{"name": "m", "quality": {"tasks": [], "pct": 0, "score": 0, "max": 0,
                                                "by_domain": {}, "answered": 0,
                                                "expected_tasks": 0, "coverage_pct": 0}}]}
    sciezka = os.path.join(tempfile.mkdtemp(), "r.md")
    write_markdown(doc, sciezka)
    tresc = open(sciezka, encoding="utf-8").read()
    assert "ts-abcdef123456" in tresc, "wersja nie trafiła do raportu"
    assert "1786 zadań" in tresc

    # 2) starszy wynik BEZ wersji jest jawnie oznaczony, nie milcząco „OK"
    doc2 = {"meta": {}, "models": []}
    write_markdown(doc2, sciezka)
    tresc2 = open(sciezka, encoding="utf-8").read()
    assert "brak wersji" in tresc2, "brak ostrzeżenia o starym formacie"

    # 3) scalenie odświeża wersję i oznacza rozjazd wobec źródła bez wersji
    zrodlo = os.path.join(tempfile.mkdtemp(), "stary.json")
    with open(zrodlo, "w", encoding="utf-8") as fh:
        json.dump({"meta": {"version": "1.0.0"}, "models": []}, fh)
    scalony = {"meta": {"version": "1.0.0"}, "models": []}
    _odswiez_wersje_zestawu(scalony, [zrodlo])
    meta = scalony["meta"]
    assert meta.get("tasks_set_label", "").startswith("ts-"), "brak świeżej wersji"
    assert "stary.json" in meta.get("tasks_drift", {}), "rozjazd nieoznaczony"


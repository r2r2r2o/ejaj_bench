"""test_0822_raport_pokazuje_tryb_przebiegu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_pokazuje_tryb_przebiegu():
    """Raport musi mówić, czy przebieg był sekwencyjny, czy z `--jobs N`.

    Zmierzone: `045256` szedł sekwencyjnie, `123120` z `--jobs 2`. Oba pliki
    wyglądały identycznie, bo raport markdown nie pokazywał trybu — a to
    warunek konieczny porównania tok/s i TTFT (B.2o).

    `concurrency = None` to zapis sprzed wprowadzenia pola, czyli przebieg
    sekwencyjny — nie „nieznany”.
    """
    from localbench.report import _tryb_przebiegu

    def model(n):
        return {"name": "m", "quality": {"concurrency": n}}

    # 1) brak pola = sekwencyjnie (nie „nieznane”)
    assert "sekwencyjnie" in _tryb_przebiegu([model(None)])
    # 2) jawnie 1 też sekwencyjnie
    assert "sekwencyjnie" in _tryb_przebiegu([model(1)])
    # 3) równolegle — z liczbą i ostrzeżeniem o tok/s
    row = _tryb_przebiegu([model(2)])
    assert "--jobs 2" in row and "tok/s" in row
    # 4) różne tryby MIĘDZY modelami = wyraźne ostrzeżenie
    row = _tryb_przebiegu([model(None), model(2)])
    assert "różny" in row, "brak ostrzeżenia o różnych trybach"

    # 5) koniec do końca: wiersz trafia do nagłówka raportu
    from localbench.report import write_markdown
    doc = {"meta": {}, "models": [{"name": "m", "quality": {
        "concurrency": 2, "tasks": [], "pct": 0, "score": 0, "max": 0,
        "by_domain": {}, "answered": 0, "expected_tasks": 0, "coverage_pct": 0}}]}
    sciezka = os.path.join(tempfile.mkdtemp(), "r.md")
    write_markdown(doc, sciezka)
    tresc = open(sciezka, encoding="utf-8").read()
    assert "Tryb przebiegu" in tresc and "--jobs 2" in tresc


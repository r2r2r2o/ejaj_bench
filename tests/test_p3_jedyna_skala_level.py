"""P3 (2026-11-26): `level` 1–6 jest JEDYNĄ skalą trudności w projekcie.

To jedyny plik, który celowo wymienia nazwę usuniętego pola: musi ją znać,
żeby udowodnić, że projekt już jej nie emituje i nie deklaruje. Wszystkie
pozostałe źródła (definicje 1786 zadań, moduły, fixtures, dokumentacja)
są od tej nazwy wolne. Stare pliki wyników spoza repozytorium mogą to pole
jeszcze zawierać — są czytane, a nadmiarowe pole jest ignorowane.
"""
from __future__ import annotations

import csv
import dataclasses
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DAWNE_POLE = "difficulty"


def test_task_nie_deklaruje_dawnej_skali():
    from localbench.tasks import Task

    pola = {f.name for f in dataclasses.fields(Task)}
    assert DAWNE_POLE not in pola
    assert "level" in pola


def test_definicje_zadan_uzywaja_wylacznie_jawnego_level():
    """Żaden z 1786 plików zadań nie wraca do dawnej skali."""
    katalog = pathlib.Path(__file__).resolve().parents[1] / "localbench" / "tasks"
    pliki = sorted(katalog.rglob("*.py"))
    assert len(pliki) > 1700
    zle = [p.name for p in pliki if DAWNE_POLE in p.read_text(encoding="utf-8")]
    assert zle == [], f"dawna skala w definicjach zadań: {zle}"


def test_summarize_grupuje_tylko_po_level():
    from localbench.quality import summarize

    rekordy = [
        {"key": "a", "domain": "git", "level": 1, "score": 1.0},
        {"key": "b", "domain": "git", "level": 6, "score": 0.0},
    ]
    q = summarize(rekordy)
    assert not any(DAWNE_POLE in k for k in q)
    assert "by_" + DAWNE_POLE not in q
    assert set(q["by_level"]) == {"1", "6"}

    # stary plik wyników: nadmiarowe pole jest ignorowane, wynik bez zmian
    stare = [dict(r, **{DAWNE_POLE: 3}) for r in rekordy]
    q2 = summarize(stare)
    assert (q2["score"], q2["max"], q2["pct"]) == (q["score"], q["max"], q["pct"])
    assert q2["by_level"] == q["by_level"]


def test_raporty_uzywaja_kolumny_level_i_naglowka_poziom(tmp_path):
    """CSV ma `level`, szczegółowy raport ma `(poziom: …)`, bez dawnej nazwy."""
    from localbench.answers_report import write_csv, write_details

    res = {"meta": {}, "models": [{
        "name": "m1",
        "quality": {"tasks": [
            {"key": "z1", "domain": "git", "title": "Zadanie", "level": 4,
             "score": 1.0, "answer": "ok", "reference": "ok"},
        ]},
        "swe": {},
    }]}

    sciezka_csv = write_csv(res, str(tmp_path / "odpowiedzi.csv"))
    with open(sciezka_csv, newline="", encoding="utf-8") as fh:
        naglowek = next(csv.DictReader(fh, delimiter=";"))
    assert "level" in naglowek
    assert not any(DAWNE_POLE in k for k in naglowek)

    sciezka_md = write_details(res, str(tmp_path / "szczegoly.md"))
    tekst = pathlib.Path(sciezka_md).read_text(encoding="utf-8")
    assert "(poziom: 4)" in tekst
    assert DAWNE_POLE not in tekst

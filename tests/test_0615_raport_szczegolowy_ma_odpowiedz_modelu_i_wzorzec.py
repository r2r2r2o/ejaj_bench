"""test_0615_raport_szczegolowy_ma_odpowiedz_modelu_i_wzorzec — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_szczegolowy_ma_odpowiedz_modelu_i_wzorzec(tmp_path):
    from localbench.answers_report import build_rows, write_csv, write_details

    results = {
        "meta": {"started": "2026-01-01 10:00", "finished": "2026-01-01 10:05"},
        "models": [{
            "name": "model-a",
            "quality": {"tasks": [
                {"key": "zagadka-bocian", "domain": "logika", "title": "Bocian", "difficulty": 2,
                 "score": 0.0, "answer": "Odpowiedź: 6", "detail": "źle"},
                {"key": "sprzedaz-sql", "domain": "dane", "title": "SQL", "difficulty": 2,
                 "score": 1.0, "answer": "SELECT 1", "detail": "ok"},
            ]},
        }],
    }
    rows = build_rows(results)
    assert len(rows) == 2
    assert rows[0]["reference"], "wiersz musi zawierać odpowiedź wzorcową"
    assert "0 razy" in rows[0]["reference"]
    assert rows[0]["verdict"].startswith("❌")

    md = write_details(results, str(tmp_path / "s.md"))
    text = open(md, encoding="utf-8").read()
    assert "Odpowiedź modelu" in text and "Poprawna odpowiedź" in text
    assert "Odpowiedź: 6" in text

    csv_path = write_csv(results, str(tmp_path / "s.csv"))
    content = open(csv_path, encoding="utf-8-sig").read()
    assert "answer" in content and "reference" in content and "model-a" in content


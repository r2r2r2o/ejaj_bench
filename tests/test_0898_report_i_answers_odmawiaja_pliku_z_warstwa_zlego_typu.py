"""test_0898_report_i_answers_odmawiaja_pliku_z_warstwa_zlego_typu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_report_i_answers_odmawiaja_pliku_z_warstwa_zlego_typu(tmp_path):
    """Wada #49: `report`/`answers` padały surowym tracebackiem, a `answers` kłamał.

    Plik z `"quality": "to nie obiekt"`:
      * `report` → `AttributeError: 'str' object has no attribute 'get'` (rc=1,
        traceback z wnętrza `report.write_markdown`),
      * `answers` → „Zapisano: …-szczegoly.md” i rc=0, czyli CICHY zły wynik
        (wpis wyglądał, jakby nie miał żadnych zadań).
    `merge`, `resume` i `answers --errors-only` taki plik od dawna odrzucają —
    teraz odmawia też wspólny loader, z nazwą modelu i warstwy.
    """
    import json
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.cli import main

    zly = tmp_path / "zly.json"
    zly.write_text(json.dumps({"meta": {"app": "localbench"},
                               "models": [{"name": "m", "quality": "to nie obiekt",
                                           "errors": []}]}), encoding="utf-8")

    for polecenie in (["report", str(zly)], ["answers", str(zly)]):
        rc = main(polecenie)
        assert rc == 2, f"{polecenie[0]}: oczekiwano rc=2 (odmowa), jest {rc}"

    # poprawny plik dalej działa (poprawka nie może zablokować normalnej pracy)
    dobry = tmp_path / "dobry.json"
    dobry.write_text(json.dumps({"meta": {"app": "localbench"},
                                 "models": [{"name": "m", "quality": {"pct": 10.0, "tasks": []},
                                             "swe": None, "errors": []}]}), encoding="utf-8")
    assert main(["report", str(dobry)]) == 0


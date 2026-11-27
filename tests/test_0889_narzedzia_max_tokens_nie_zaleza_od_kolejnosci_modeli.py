"""test_0889_narzedzia_max_tokens_nie_zaleza_od_kolejnosci_modeli — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_narzedzia_max_tokens_nie_zaleza_od_kolejnosci_modeli(tmp_path):
    """Wady #40 i #41: narzędzia liczyły REKORDY zamiast ZADAŃ.

    #40 (zmierzone): `podnies_max_tokens` robił `out[key] = …` w pętli po modelach.
    Dwa modele z tym samym zadaniem uciętym na 900 i 1500 tokenów dawały RÓŻNY plan
    zależnie od kolejności w pliku:

        models = [a(900), b(1500)]  ->  „zuzyte 1500”, limit 1250
        models = [b(1500), a(900)]  ->  „zuzyte  900”, limit 1250   ← za mało dla b

    Ten sam plik, dwa różne raporty — a limit ma zmieścić NAJDŁUŻSZĄ odpowiedź.

    #41 (zmierzone): `audit_max_tokens --przebieg` tworzył wpis per model, więc
    jedno zadanie ucięte w dwóch modelach dawało „Zadań uciętych w przebiegu: 2”.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _m(nazwa, zuzyte):
        return {"name": nazwa, "quality": {"tasks": [{
            "key": "mat-rownanie", "score": 0.0, "finish_reason": "length",
            "tokens_out": zuzyte, "error": False}]}}

    a, b = _m("a", 900), _m("b", 1500)
    p1 = tmp_path / "prosty.json"
    p2 = tmp_path / "odwrocony.json"
    p1.write_text(json.dumps({"meta": {}, "models": [a, b]}), encoding="utf-8")
    p2.write_text(json.dumps({"meta": {}, "models": [b, a]}), encoding="utf-8")

    sys.path.insert(0, root)
    from tools.podnies_max_tokens import plan
    from tools.audit_max_tokens import z_przebiegu

    plan1 = plan(str(p1))["mat-rownanie"]
    plan2 = plan(str(p2))["mat-rownanie"]
    assert plan1["nowy"] == plan2["nowy"], \
        f"limit zależy od kolejności modeli: {plan1['nowy']} vs {plan2['nowy']}"
    assert plan1["zuzyte"] == plan2["zuzyte"] == 1500, \
        f"nie wzięto najgorszego przypadku: {plan1['zuzyte']} vs {plan2['zuzyte']}"

    # #41: jedno zadanie, nie dwa
    rek = z_przebiegu(str(p1))
    assert len(rek) == 1, f"zadanie policzone {len(rek)}× zamiast raz"
    assert rek[0]["zuzyte"] == 1500, f"nie najgorszy przypadek: {rek[0]['zuzyte']}"

    # spójność obu narzędzi na tym samym pliku
    r = subprocess.run([sys.executable, "tools/audit_max_tokens.py", "--przebieg", str(p1)],
                       capture_output=True, text=True, cwd=root)
    assert "Zadań uciętych w przebiegu: 1" in r.stdout, r.stdout[:300]


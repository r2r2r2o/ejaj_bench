"""test_0760_wymagania_nie_placa_za_nieobecnosc — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wymagania_nie_placa_za_nieobecnosc():
    """Warunek „NIE używa X" nie może dawać punktu sam z siebie.

    W kilku fabrykach oceny (`cs_static`, `_tf_evaluator`, `_ps_evaluator`,
    `_bash_safe_script`, `_ts_quality`) punkt dostawało spełnienie warunku
    NEGATYWNEGO — a ten jest prawdziwy o dowolnym tekście, także o „42".
    Odpowiedź, która nie trafia ANI JEDNEGO wymagania, ma dostać zero.
    """
    from localbench.quality import _evaluate

    odp = ["42", "```python\nprint(1)\n```", "qwerty"]
    zle = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue
        for a in odp:
            # Brak toolchainu (INFRASTRUKTURA) to brak pomiaru, nie wynik.
            try:
                ocena = _evaluate(t, a)[0]
            except Exception as exc:  # noqa: BLE001
                if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                    break
                raise
            # wyjątek: „42" bywa POPRAWNĄ odpowiedzią (rozum-ciag: ciąg 2,6,12,20,30,?)
            if t.solution.strip().startswith("42") or t.solution.strip() == "42":
                continue
            if ocena > 0.10:
                zle.append((t.key, t.kind, a[:18], round(ocena, 2)))
    assert not zle, f"warunek negatywny daje punkty ({len(zle)}): {zle[:10]}"


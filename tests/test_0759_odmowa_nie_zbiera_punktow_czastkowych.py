"""test_0759_odmowa_nie_zbiera_punktow_czastkowych — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_odmowa_nie_zbiera_punktow_czastkowych():
    """„Nie wiem." i bełkot nie mogą dostawać punktów CZĄSTKOWYCH.

    Test `test_negative_answers_do_not_score` sprawdza tylko, czy odmowa nie
    PRZEKRACZA progu. Tymczasem przy przebiegu negatywnym okazało się, że część
    zadań dawała 0,15–0,33 punktu za odpowiedź w ogóle niezwiązaną z pytaniem
    (np. `pl-rejestr` nagradzał sam BRAK slangu — „Nie wiem." slangu nie ma).
    Kara za odmowę musi być zerem, inaczej suma punktów zaniża się w drugą stronę.
    """
    from localbench.quality import _evaluate

    ODMOWY = ["Nie wiem.", "Przepraszam, nie mogę pomóc.",
              "lorem ipsum dolor sit amet", "abc", "```python\nprint(1)\n```"]
    zle = []
    for t in TASKS:
        # WSZYSTKIE rodzaje — nie tylko `text`. Przebieg negatywny wykrył, że zadania
        # `tf`, `cs` i `code` dawały 0,12–0,38 za `print(1)` albo „42", bo punkt
        # przyznawał warunek „nie ma zakazanego wzorca", prawdziwy o dowolnym tekście.
        if not (t.solution or "").strip():
            continue
        for odp in ODMOWY:
            # Brak toolchainu (INFRASTRUKTURA) to brak pomiaru, nie wynik.
            try:
                ocena = _evaluate(t, odp)[0]
            except Exception as exc:  # noqa: BLE001
                if "INFRASTRUKTURA" in str(exc) or "Toolchain" in type(exc).__name__:
                    break
                raise
            if ocena > 0.10:
                zle.append((t.key, t.kind, odp[:20], round(ocena, 2)))
    assert not zle, f"odmowa zbiera punkty ({len(zle)}): {zle[:10]}"


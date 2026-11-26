"""test_0831_forma_nie_otwiera_drzwi_smieciom — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_forma_nie_otwiera_drzwi_smieciom():
    """Druga strona: dodane warianty nie mogą przepuścić odpowiedzi bez treści."""
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zadania = {t.key: t for t in get_tasks()}
    smieci = ["Odpowiedź niepełna.", "Nie wiem.", "To zależy od kontekstu i od wymagań.", "123"]
    zle = []
    for key in ("wniosk-h-sprzecznosc-warunkow", "json-h-null-vs-brak",
                "docker-v-siec-kontenerow", "dane-pulapka-mediana"):
        for sm in smieci:
            ocena, _ = _evaluate(zadania[key], sm)
            if ocena >= 2 / 3:
                zle.append((key, sm, round(ocena, 2)))
    assert not zle, f"śmieć przeszedł próg po dodaniu wariantów formy: {zle}"


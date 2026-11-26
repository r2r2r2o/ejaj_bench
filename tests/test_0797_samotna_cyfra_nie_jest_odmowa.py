"""test_0797_samotna_cyfra_nie_jest_odmowa — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_samotna_cyfra_nie_jest_odmowa():
    """Odpowiedź „2” na „Wynik: <liczba>” to poprawna odpowiedź, nie odmowa.

    `_is_refusal` odrzucał wszystko krótsze niż 2 znaki, więc samotna cyfra
    dostawała 0.0 z komunikatem „brak odpowiedzi / odmowa”. Przy zadaniach
    z formatem `Wynik: <liczba>` to jest odpowiedź w pełni poprawna — brak
    jej jedynie ozdobników.
    """
    from localbench.tasks._internal.ext import _is_refusal

    assert _is_refusal("2") is False
    assert _is_refusal("0") is False
    assert _is_refusal(" 7 ") is False
    # prawdziwe odmowy i puste dalej odrzucane
    assert _is_refusal("") is True
    assert _is_refusal("   ") is True
    assert _is_refusal("Nie wiem.") is True


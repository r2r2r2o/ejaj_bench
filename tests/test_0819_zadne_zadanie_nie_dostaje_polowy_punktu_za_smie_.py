"""test_0819_zadne_zadanie_nie_dostaje_polowy_punktu_za_smie_ — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zadne_zadanie_nie_dostaje_polowy_punktu_za_smieć():
    """Zdanie-śmieć nie może dać połowy punktu w ŻADNYM zadaniu.

    Historia: `yaml-podstawy` dawało 0,50 za samo „kontekstu”, bo grupa
    zawierała klucz `tekst`, a `trafienie()` dopasowuje w środku wyrazu
    („kon-**tekst**-u”). Taka odpowiedź nie przechodziła progu 2/3, ale
    była o krok — i to ona decydowała w zadaniach z 2–4 grupami.

    Poprawka mechanizmu (granice wyrazów) została ZMIERZONA I ODRZUCONA
    (B.2m: 3× więcej fałszywych zer niż naprawionych punktów). Poprawka
    w DANYCH: usunięto klucze `tekst`, `i`, `n` z trzech zadań.

    Bramka pilnuje wyniku, nie metody: żaden klucz nie może dawać śmieciowi
    >= 0,5, czyli połowy wymagań.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    smiec = "To zależy od kontekstu i od wymagań."
    zle = []
    for zad in get_tasks():
        if zad.kind != "text":
            continue
        try:
            ocena, _ = _evaluate(zad, smiec)
        except Exception:
            continue
        if ocena >= 0.5:
            zle.append((zad.key, round(ocena, 2)))

    assert not zle, f"zdanie-śmieć dostaje >= 0,5 w {len(zle)} zadaniach: {zle[:6]}"


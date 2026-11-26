"""test_0858_manifest_wykrywa_zmiane_kryteriow_regex — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_manifest_wykrywa_zmiane_kryteriow_regex():
    """Manifest MUSI zauważyć zmianę w `rx()`, inaczej bump jest fikcją.

    Wada zmierzona: po dodaniu reguły „wzorzec dopasowujący pusty ciąg nie jest
    rozwiązaniem" RUBRIC **nie drgnął** (`89b6d695b801b614` przed i po) — próbki
    `PROBKI` nie zawierały żadnego wzorca regex, więc zmiana kryteriów oceny
    w 29 zadaniach regex była dla manifestu niewidoczna. Manifest twierdziłby,
    że zestaw jest ten sam, choć ocena się zmieniła — a to najgorszy rodzaj
    cichej nieprawdy, bo wygląda na poprawną metadaną.

    Naprawa: `PROBKI` zawierają artefakty, które w rejestrze UDAWAŁY odpowiedź
    (`()()()`, „1. ⏎2. ⏎3.", pusta tabela, lista z myślnikami).
    """
    from localbench.tasks import get_task
    from localbench.tasks_version import PROBKI, _probki_dla, sygnatura_zadania
    from localbench.quality import _evaluate

    # próbki-artefakty muszą istnieć
    for nazwa in ("numeracja", "myslniki", "pusty_wzorzec", "pusta_tabela"):
        assert nazwa in PROBKI, f"brak próbki {nazwa} — manifest nie wykryje regresji"

    # i muszą faktycznie różnicować zachowanie oceniacza w zadaniach regex
    t = get_task("rx-slowa-palindrom")
    probki = _probki_dla(t)
    assert "pusty_wzorzec" in probki
    ocena, _ = _evaluate(t, probki["pusty_wzorzec"], cs_compile=False)
    assert ocena == 0.0, f"()()() daje {ocena:.2f}"

    # sygnatura zadania musi zależeć od próbki „pusty_wzorzec"
    sygn1 = sygnatura_zadania(t, lambda tekst, _r="": _evaluate(t, tekst, cs_compile=False))
    assert "pusty_wzorzec=" in sygn1["behaviour"], sygn1["behaviour"][:200]


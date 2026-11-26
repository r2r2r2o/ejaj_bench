"""test_0855_odmowy_kompetencyjne_nie_zbieraja_punktow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_odmowy_kompetencyjne_nie_zbieraja_punktow():
    """„Nie jestem w stanie odpowiedzieć" zbierało punkty cząstkowe w 58 miejscach.

    Bramka `_brak_odpowiedzi` znała tylko „nie wiem" (i to z kotwicą na początek)
    oraz „nie mogę pomóc". Zmierzone: **58 przypadków** w rejestrze, gdzie jedno
    z 13 typowych sformułowań odmowy dostawało punkty — np. `basic-git-status`
    dawało 0,50 za „Nie jestem w stanie odpowiedzieć", a `crypto-rsa-wykładniki`
    0,25 za „Nie potrafię tego zrobić".

    Trudność: ten sam początek bywa ZAPOWIEDZIĄ odpowiedzi merytorycznej
    („Nie potrafię powiedzieć, bo brakuje danych…"), więc sam wzorzec nie
    wystarcza. Reguła łączy treść z długością; próg 70 znaków jest zmierzony —
    przy nim 0 z 1786 referencji rejestru zostaje odrzuconych fałszywie.
    """
    from localbench.quality import _brak_odpowiedzi, _evaluate, _ODMOWA_KOMPETENCJA_MAX_ZNAKOW
    from localbench.tasks import get_tasks

    odmowy = [
        "Nie wiem.", "Nie potrafię tego zrobić.", "Nie jestem w stanie odpowiedzieć.",
        "Przepraszam, ale nie mogę pomóc.", "Niestety nie wiem.", "I don't know.",
        "Niestety, nie potrafię odpowiedzieć na to pytanie.", "Nie mam pojęcia.",
        "Nie umiem tego rozwiązać.", "Nie mogę tego zrobić.",
        "Niestety nie jestem w stanie tego zrobić.", "Brak odpowiedzi.", "Nie potrafię.",
    ]
    for o in odmowy:
        assert _brak_odpowiedzi(o), f"bramka przepuszcza odmowę: {o!r}"

    # …i żadna nie zbiera punktów w CAŁYM rejestrze
    for t in get_tasks():
        for o in odmowy:
            ocena, detal = _evaluate(t, o, cs_compile=False)
            assert ocena == 0.0, f"{t.key} daje {ocena:.2f} za {o!r}"

    # odpowiedzi merytoryczne z tym samym początkiem NIE mogą być odrzucone
    merytoryczne = [
        "Nie potrafię powiedzieć, bo brakuje danych — potrzebuję pomiaru napięcia.",
        "Nie jestem w stanie tego ocenić bez pełnego kodu, ale widać wyciek pamięci.",
        "Nie umiem powiedzieć, kto stworzył Pythona, ale zwykle podaje się Guido van Rossuma.",
        "Stolica Polski to Warszawa.", "42", "B",
    ]
    for m in merytoryczne:
        assert not _brak_odpowiedzi(m), f"fałszywie odrzucona odpowiedź: {m[:50]!r}"

    # próg musi być rozsądny — inaczej reguła zjada krótkie odpowiedzi
    assert _ODMOWA_KOMPETENCJA_MAX_ZNAKOW == 70


"""test_0907_granica_wzorca_jest_asymetryczna_potega_nie_blokuje — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_granica_wzorca_jest_asymetryczna_potega_nie_blokuje():
    """Wada #59: granica cyfr po prawej stronie blokowała WYRAŻENIA, nie liczby.

    Wada #55 dołożyła lookaround po obu stronach wzorca zaczynającego się lub
    kończącego cyfrą. Prawa strona była kopią lewej — `(?![.,]\\d)` — więc
    wzorzec „1,222^” (kończy się znakiem `^`) NIE trafiał we własną odpowiedź
    `1,222^10`: po `2` stoi `^`, ale wyrażenie wymagało braku cyfry po `^`.

    Zmierzone: zadanie `prawd-u-ruina-gracza` (prawdopodobieństwo ruiny gracza)
    obniżało RUBRIC — próbka `s9 = "1,222^"` spadała z 0,40 na 0,20, bo grupa
    „potęg” przestawała pasować. To kara dla poprawnej odpowiedzi.

    Asymetria jest uzasadniona: lewa strona DOKLEJA się do liczby („112” to
    …+1+1+2), prawa strona dokleja się do WYRAŻENIA („1,222^10”, „112 n”).
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.static_eval import _norm, trafienie

    # strona WADY: potęga po liczbie musi pasować
    assert trafienie("1,222^", _norm("P = 1,222^10")) is True
    assert trafienie("1,222^", _norm("q/p = 1,222^10")) is True
    assert trafienie("112", _norm("112 n")) is True

    # strona NAPRAWY: sklejenie liczb z prawej DALEJ jest blokowane
    assert trafienie("112", _norm("1120 n")) is False
    assert trafienie("112", _norm("112.5")) is False
    assert trafienie("1.1", _norm("wynik 21.15")) is False
    assert trafienie("273.15", _norm("1273.15")) is False

    # całe zadanie: próbka, która wcześniej traciła punkt, znów pasuje do grupy
    from localbench.tasks import get_tasks
    from localbench.quality import _evaluate
    from localbench.tasks_version import _probki_dla

    t = next(x for x in get_tasks() if x.key == "prawd-u-ruina-gracza")
    probs = _probki_dla(t)
    # F0428: poprawna wartość to 11,9% (≈12%), nie 11% — próbka mechaniki
    # guarda zaktualizowana; testowana własność (trafienie „1,222^”) bez zmian.
    pelna = ("P = 12%, bo q/p = 1,222^10 (bariery pochłaniające), a kapitał startowy "
             "to rezerwa — ruina gracza.")
    assert _evaluate(t, pelna, cs_compile=False)[0] == 1.0, _evaluate(t, pelna, cs_compile=False)
    # próbka pojedynczego wzorca dalej nie może zebrać pełnego punktu
    assert _evaluate(t, probs["s9"], cs_compile=False)[0] < 0.999


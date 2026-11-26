"""test_0915_zbiornik_ma_poprawny_klucz_odpowiedzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zbiornik_ma_poprawny_klucz_odpowiedzi():
    """Wada #68 (znaleziona przez ocenę zewnętrzną): klucz był OBiektywnie zły.

    1/6 + 1/12 - 1/8 = 4/24 + 2/24 - 3/24 = 3/24 = 1/8 zbiornika na godzinę,
    więc zbiornik napełnia się w **8 godzin**. Zadanie miało
    `number_is(4.8)`, a `expect` twierdził „= 5/24” — czyli sam klucz był
    równie błędny jak odpowiedź, którą karał.

    Dlatego `validate_tasks` tego NIE łapał: sprawdza, czy referencja zgadza się
    z kluczem, a tu oba były złe w ten sam sposób. To pokazuje granicę kontroli
    spójności — potrzebna jest niezależna weryfikacja treści.
    """
    import sys
    import os
    from fractions import Fraction

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.quality import _evaluate
    from localbench.tasks import get_task

    # sama matematyka — niezależnie od kodu: 1/6 + 1/12 - 1/9 = 5/36 -> 7,2 h
    netto = Fraction(1, 6) + Fraction(1, 12) - Fraction(1, 9)
    assert netto == Fraction(5, 36)
    assert Fraction(1) / netto == Fraction(36, 5)      # 7,2 godziny

    t = get_task("rozum-zbiornik")
    assert _evaluate(t, "7,2 godziny")[0] == 1.0
    assert _evaluate(t, "7.2")[0] == 1.0
    # strona WADY: błędna liczba nie może dostawać punktu
    assert _evaluate(t, "4.8")[0] == 0.0
    assert _evaluate(t, "4,8 godziny")[0] == 0.0
    # i najważniejsze: SAM PROMPT nie może dawać punktu (dane dobrane tak,
    # żeby odpowiedź 7,2 nie występowała w treści — wcześniejsza wersja miała
    # „w 8 godzin” i wynik 8, więc prompt zaliczał zadanie sam sobie)
    assert _evaluate(t, t.prompt)[0] == 0.0


"""test_0676_number_is_accepts_answer_at_either_edge — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_number_is_accepts_answer_at_either_edge():
    """Wynik na końcu DŁUGIEGO uzasadnienia i w krótkiej odpowiedzi — oba dają punkt.

    Modele najczęściej kończą wynikiem, a odpowiedzi referencyjne w rejestrze
    zaczynają się od niego („324. Liczymy…”). Sprawdzamy, że żaden z tych stylów
    nie jest karany — punkt zależy od treści, nie od układu odpowiedzi.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    T = {t.key: t for t in get_tasks()}
    # 3.27 h podane na końcu długiego uzasadnienia
    dlugie = "Sumujemy wydajności: 1/6 + 1/12 + 1/18 - 1/9. Wspólny mianownik 36.\n" \
             "Wynik: 3,27 h"
    assert _evaluate(T["v-top-zbiornik-trzy-krany"], dlugie)[0] == 1.0
    # ten sam wynik w krótkim nagłówku
    assert _evaluate(T["v-top-zbiornik-trzy-krany"], "Czas: 3,27 h")[0] == 1.0
    # wynik podany w ŚRODKU długiego wywodu, a na końcu inna liczba: punktu nie ma.
    # Konkluzja to krótki nagłówek albo ostatnia linia — nie środek rozumowania.
    # (Pierwsza linia jest długa, więc nie łapie się na nagłówek.)
    srodek = ("Najpierw oznaczmy czasy wszystkich kranów i odpływu, potem sprowadźmy "
              "wszystko do wspólnego mianownika i policzmy wydajność netto: 3,27 h.\n"
              "Sprawdzenie: 1/6 + 1/12 + 1/18 - 1/9 = 5/36, czyli odwrotność to 7,2\n"
              "Odpowiedź końcowa: 5 h")
    assert _evaluate(T["v-top-zbiornik-trzy-krany"], srodek)[0] == 0.0


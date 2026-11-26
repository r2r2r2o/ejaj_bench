"""test_0675_number_is_ignores_trap_values_in_the_middle — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_number_is_ignores_trap_values_in_the_middle():
    """Fałszywe pozytywy 20261111: liczba musi być KONKLUZJĄ, nie „gdziekolwiek”.

    Trzy realne przypadki z przebiegu `bench-20261111-124143`, w których stara
    reguła („wartość gdziekolwiek w odpowiedzi”) dawała punkt za liczbę, która
    wynikiem nie była. Każdy z nich to fałszywy pozytyw w sprawozdaniu modelu.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    T = {t.key: t for t in get_tasks()}

    # „Następna: 42 … Następna: 56” — wynik podany na końcu to 56, nie 42
    ciag = "Następna: 42\nUzasadnienie: 2 * 3 = 6, potem 12, 20.\nNastępna: 56"
    assert _evaluate(T["rozum-ciag"], ciag)[0] == 0.0

    # ojciec 36 poprawnie, ale odpowiedź ma format `Ojciec: <liczba>` — kotwica
    # rozstrzyga; syn_wiek: 12 nie może uratować odpowiedzi
    ojciec = '{"arguments": {"ojciec_wiek": 40, "syn_wiek": 12}}'
    assert _evaluate(T["v-top-wiek-ojciec-syn"], ojciec)[0] == 0.0
    # a poprawna wartość przy etykiecie nadal daje punkt
    assert _evaluate(T["v-top-wiek-ojciec-syn"], "Ojciec: 36")[0] == 1.0

    # Prawdziwa odpowiedź z przebiegu: model kręci się wokół M = 10, ale kończy
    # na „Córka ma teraz (−10) lat”. Konkluzja = nagłówek + ostatnia linia z liczbą;
    # „10” z rozumowania (w środku) NIE daje punktu, bo córka ma −10, nie 10.
    wiek = ("Okej, sprawdźmy to krok po kroku! Mama jest M lat starsza od córki.\n"
            "5. Rozwiązujemy równanie: M + 20 = 2C + 40, więc M = 2C + 20\n"
            "8. Porównujemy oba równania: 2M = 20, czyli M = 10\n"
            "9. Teraz możemy obliczyć wiek córki:\n"
            "C = M - 20 = 10 - 20 = -10\n\n"
            "Okazało się, że odpowiedź „5” jest pułapką! Córka ma teraz (-10) lat")
    assert _evaluate(T["rozum-pulapka-wiek"], wiek)[0] == 0.0


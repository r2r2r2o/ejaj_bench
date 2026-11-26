"""test_1239_0153_vector_wrong_claims — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0153_vector_wrong_claims():
    cases = [
        ('vec-h-rownoleglosc', 'a) k = -2. b) Iloczyn wektorowy jest zerowy. c) Wektory są zgodnie skierowane; v jest dwa razy dłuższy.'),
        ('vec-u-objętość', 'a) Iloczyn mieszany = -15. b) Objętość = 15. c) Nie są współpłaszczyznowe, są liniowo niezależne. d) Po zamianie b i c wynik +15; antysymetryczność zmienia znak.'),
        ('vec-u-baza-zmiana', 'Układ równań: α + β = 2 i α - β = 1. Po pomnożeniu przez macierz odwrotną bazy współczynniki wynoszą α = 1/2 oraz β = 3/2.'),
        ('vec-h-suma-trojkat', 'Dla sumy i różnicy zakres długości wynosi od 0 do 8. To nierówność trójkąta. Dla sumy minimum osiągają wektory przeciwne, maksimum wektory zgodne; dla różnicy te role się zamieniają.'),
        ('vec-h-suma-trojkat', 'Dla sumy i różnicy zakres długości wynosi [0,8]. To nierówność trójkąta. Minimum przy przeciwnych, maksimum przy zgodnych.'),
        ('vec-v-iloczyn-wektorowy-pole', 'Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu wektorów, a jego długość daje pole równoległoboku; przekątna wyznacza trójkąt.'),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, t.solution)[0] == 1, (key, _evaluate(t, t.solution))
        assert _evaluate(t, bad)[0] < 1, (key, _evaluate(t, bad))
    t = get_task('vec-h-rownoleglosc')
    assert _evaluate(t, 'k=-2; iloczyn wektorowy jest zerowy. Wektory nie są zgodnie skierowane, są przeciwnie skierowane; v jest dwa razy dłuższy.')[0] == 1
    t = get_task('vec-v-iloczyn-wektorowy-pole')
    assert _evaluate(t, 'Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu, a połowa pola równoległoboku jest wyznaczana przez przekątną.')[0] < 1


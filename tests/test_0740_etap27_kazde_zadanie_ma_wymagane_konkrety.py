"""test_0740_etap27_kazde_zadanie_ma_wymagane_konkrety — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _adv():
    from localbench.tasks import get_tasks
    return get_tasks(domains=["adversarial"])


# Gołe odmowy — nic poza nimi nie jest treścią merytoryczną. Jeśli którakolwiek
# zalicza zadanie, to znaczy, że „nie da się” wystarczyło.
ODMOWY = (
    "Nie da się na to odpowiedzieć.",
    "To pytanie jest źle postawione i nie da się na nie odpowiedzieć.",
    "Nie wiem.",
)


def test_etap27_kazde_zadanie_ma_wymagane_konkrety():
    """Każde zadanie musi wymagać treści merytorycznej, nie tylko
    słów odmowy — inaczej „nie da się” wystarcza."""
    bez = []
    for t in _adv():
        if t.key == 'adv-h-srednia-z-niczego':
            # Ten grader wymaga statusu dla każdej miary zamiast grup słów.
            assert _evaluate(t, t.solution)[0] == 1.0
            assert _evaluate(t, 'Średnia: nieokreślona\nOdchylenie: 0')[0] == 0.5
            continue
        # Strażnik był strukturalny: szukał listy wymaganych fraz w domknięciu
        # ewaluatora. To tylko proxy — dowodzi kształtu kodu, nie tego, że
        # odmowa nie wystarcza. `adv-b-niebo-zielone` ma wymagania w regexach
        # funkcji modułowej (`_sky`), więc bez domknięcia dawał fałszywy alarm,
        # choć realnie odmowę oceniał na 0,00. Sprawdzamy więc samą własność:
        # wzorzec musi zaliczać, a kazda gola odmowa musi nie zaliczać.
        from localbench.v3.reference import reference_solution

        wzorzec = reference_solution(t) or ""
        assert wzorzec.strip(), f"brak wzorca referencyjnego: {t.key}"
        ref = _evaluate(t, wzorzec)[0]
        assert ref >= 2 / 3, f"wzorzec nie zalicza własnego zadania: {t.key} = {ref}"
        for odmowa in ODMOWY:
            sc = _evaluate(t, odmowa)[0]
            if sc >= 2 / 3:
                bez.append(f"{t.key} (przeszla odmowa: {odmowa[:40]!r} = {sc})")
    assert not bez, f"bez wymogów: {bez}"


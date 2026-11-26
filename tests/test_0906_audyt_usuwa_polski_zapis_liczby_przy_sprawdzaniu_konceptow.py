"""test_0906_audyt_usuwa_polski_zapis_liczby_przy_sprawdzaniu_konceptow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_audyt_usuwa_polski_zapis_liczby_przy_sprawdzaniu_konceptow():
    """Wada #58: narzędzie audytu zgłaszało fałszywy problem.

    `_drop_concept_conservative` usuwa z odpowiedzi słowa należące do konceptu,
    żeby sprawdzić, czy ocena spadnie. Dla konceptu „relacja” (wzorce: `4`,
    `0.75`) tekst referencji zawierał **`0,75`** — z przecinkiem. Usunięcie
    „0.75” nic nie robiło, koncept ZOSTAWAŁ w odpowiedzi, więc ocena słusznie
    była 1,00, a audyt raportował „brak konceptu #3: wynik 1.00, oczekiwano
    0.00-0.99”. Fałszywy alarm na zadaniu `llm-tokenizacja`.

    Po naprawie: przy liczbach usuwamy oba warianty separatora — i ocena spada.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.tasks import get_tasks
    from tools.audit_answers import _drop_concept_conservative

    t = next(x for x in get_tasks() if x.key == "llm-tokenizacja")
    pairs = getattr(t.evaluator, "pairs")
    ref = t.solution or t.expect
    # koncept #3 to relacja token/znak: „4”, „0.75” …
    idx = next(i for i, (label, _w) in enumerate(pairs) if "relac" in label.lower())
    przycieta = _drop_concept_conservative(ref, idx, pairs)

    # strona WADY: w przyciętym tekście NIE może zostać żadna liczba konceptu
    assert "0,75" not in przycieta, przycieta
    assert "0.75" not in przycieta, przycieta
    # strona NAPRAWY: ocena musi spaść poniżej 1,0 (koncept zniknął naprawdę)
    ocena, _ = t.evaluator(przycieta, "")
    assert ocena < 0.999, f"koncept nie został usunięty — ocena {ocena}"


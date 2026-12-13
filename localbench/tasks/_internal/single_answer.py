"""Jeden wynik liczbowy: osłona `number_is` dla kart core-v1 101–125.

`number_is` czyta liczbę przy ostatniej etykiecie albo w konkluzji, ale przyjmuje
konkluzję z alternatywą („2 lub 3”) i nie widzi poprawki bez etykiety
(„160 km. Poprawka: 200 km.”). Osłona odrzuca alternatywę między liczbami
i oddaje ocenę fragmentowi po ostatniej poprawce, jeśli ten zawiera liczbę.
Atrybut `params` zostaje, bo `register()` wiąże przez niego etykietę z polecenia.
"""
from __future__ import annotations

import re
from typing import Callable

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics

_NUMBER = r'[-+]?\d+(?:[.,]\d+)?'
# Liczba, opcjonalnie z jednostką („6 uczniów”, „160 km”), potem spójnik alternatywy i druga liczba.
# „czy” pominięto: w pytaniach pomocniczych („2 czy 3 ważenia?”) nie jest odpowiedzią.
ALTERNATIVE = re.compile(_NUMBER + r'\s*(?:[^\W\d_]{1,12}\.?\s*)?(?:\blub\b|\balbo\b|\bor\b|\bewentualnie\b)'
                         r'\s*(?:[^\W\d_]{1,12}\s+)?' + _NUMBER)
# Poprawka po wyniku: „Poprawka:”, „Korekta:”, „? Nie, …”, „Ostatecznie …”.
CORRECTION = re.compile(r'\b(?:poprawka|korekta|errata|sprostowanie|ostatecznie|wlasciwie)\b\s*[:,—–-]?|'
                        r'\?\s*nie\b\s*[,:—–-]?')

Evaluator = Callable[[str, str], tuple[float, str]]


def single_answer(base: Evaluator, *, normalize: Callable[[str], str] | None = None) -> Evaluator:
    def _ev(text: str, reference: str = '') -> tuple[float, str]:
        shown = presentation_text(text).replace('−', '-')
        if normalize:
            shown = normalize(shown)
        folded = fold_diacritics(shown).lower()  # ta sama długość co `shown`
        if ALTERNATIVE.search(folded):
            return 0.0, 'alternatywny wynik („X lub Y”)'
        corrections = list(CORRECTION.finditer(folded))
        if corrections:
            tail = shown[corrections[-1].end():]
            if re.search(r'\d', tail):
                score, detail = base(tail, reference)
                return score, 'po poprawce: ' + detail
        return base(shown if normalize else text, reference)

    _ev.params = base.params  # type: ignore[attr-defined]
    return _ev

"""Opisowa zbieżność liczb: nie jest oceną przecieku ani parserem semantycznym.

Referencja pochodzi z metadanych evaluatora, nie z niezależnego sprawdzenia.
Znaki i proste liczby dziesiętne/wykładnicze są porównywane przez Decimal;
przecinek jest separatorem dziesiętnym, a nie tysięcy. Zbieżność może być daną
wejściową, negacją lub cytatem; brak zbieżności nie wyklucza parafrazy, ułamka,
wyrażenia, słów czy innych formatów. Licznik może ujawniać informacje.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import math
import re
from typing import Any

_MAX_TEXT = 100_000
_MAX_TOKEN = 100
_TOKEN = re.compile(
    r'(?<![\w.,+\-−])[+\-−]?[0-9]+(?:[.,][0-9]+)?'
    r'(?:[eE][+\-]?[0-9]+)?(?!\w|[.,][0-9])'
)


def public_numeric_overlap(value: Any) -> dict[str, Any] | None:
    """Tylko bezpieczny kształt sygnału; brak/zero nie pojawia się publicznie.

    Nie kopiujemy dowolnych kluczy ani wartości z nieufnych zagnieżdżonych pól.
    Dane niepoprawne nie zostają po cichu zamienione na zero.
    """
    if value is None:
        return None
    if isinstance(value, dict):
        status, count = value.get('status'), value.get('liczba')
        if status == 'ograniczony' and type(count) is int and 0 <= count <= _MAX_TEXT:
            return {'status': 'ograniczony', 'liczba': count} if count else None
        if status == 'nieznany' and count is None:
            return {'status': 'nieznany', 'liczba': None}
    return {'status': 'nieznany', 'liczba': None}


def numeric_overlap(text: Any, expected: Any) -> dict[str, Any]:
    """Licznik trafień lub unknown, bez kopiowania tekstu i oczekiwanej wartości."""
    unknown = {'status': 'nieznany', 'liczba': None}
    if type(text) is not str or len(text) > _MAX_TEXT:
        return unknown
    if type(expected) not in (int, float):
        return unknown
    if type(expected) is int and expected.bit_length() > 333:
        return unknown
    if type(expected) is float and not math.isfinite(expected):
        return unknown
    try:
        reference_text = str(expected)
        if len(reference_text) > _MAX_TOKEN:
            return unknown
        reference = Decimal(reference_text)
    except (ValueError, InvalidOperation, OverflowError):
        return unknown
    count = 0
    for match in _TOKEN.finditer(text):
        token = match.group()
        if len(token) > _MAX_TOKEN:
            return unknown
        try:
            value = Decimal(token.replace('−', '-').replace(',', '.'))
        except (ValueError, InvalidOperation, OverflowError):
            return unknown
        if value == reference:
            count += 1
    return {'status': 'ograniczony', 'liczba': count}

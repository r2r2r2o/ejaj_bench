"""Jeden wynik prawdopodobieństwa przy etykiecie z polecenia: osłona dla kart core-v1 126–150.

`prob_set` i `frac_or_dec` szukają poprawnej wartości w całej odpowiedzi, więc przyjmują
„P = 10/13 lub 3/13” i „P = 10/13. Poprawka: 0,4”. Tu decyduje jeden wynik:

1. ostatnia etykieta z polecenia (np. `P(B|wadliwa) =`) albo gołe `P =`; bez niej ostatnie
   „Wynik:”/„Odpowiedź:”, potem dowolne `P(…) =`, „z prawdopodobieństwem …”/„prawdopodobieństwo
   … wynosi …”, a w końcu ostatnia niezanegowana i nieodrzucona wartość ostatniego zdania
   („Nie 1/3, lecz 1/4”, ale nie „1/4 to błędny wynik”);
2. poprawka po etykiecie („Poprawka: 0,4”, „? Nie, 3/13”) zastępuje wynik;
3. alternatywa („lub”, „albo”, „czy”) unieważnia wynik;
4. każdy prosty człon łańcucha przy etykiecie („10/13 ≈ 0,769 = 76,9%”) musi być poprawny;
   człony-wyrażenia („0,02/0,026”, „0,4·0,05”) pomija się;
5. ułamek musi mieć dokładną wartość, a liczba dziesiętna albo procent musi być poprawnie
   zaokrąglona i mieć co najmniej dwa miejsca po przecinku jako ułamek (0,77, 77%).
"""
from __future__ import annotations

import re
from fractions import Fraction
from typing import Callable

from localbench.answer_fields import normalize_tex_fractions, presentation_text
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

Evaluator = Callable[[str, str], tuple[float, str]]

_VALUE = re.compile(r'\s*(\d+)\s*/\s*(\d+)(?![\d/,.])|\s*(\d+)(?:[.,](\d+))?\s*(%?)')
_EXPRESSION = re.compile(r'\s*(?:[+*·×/^:]|-\s*\d)')
_FINAL = re.compile(r'\b(?:wynik|odpowiedz|odp|answer)\s*[:=]')
_ANY_P = re.compile(r'\bp\s*(?:\([^)\n]{0,60}\))?\s*(?:=|≈)')
_PLAIN_P = re.compile(r'\bp\s*(?:=|≈)')
_WORDED = re.compile(r'\bz\s+prawdopodobienstwem\s*|\bprawdopodobienstw\w*[^=≈\n\d.;]{0,50}?(?:\bwynosi\b|\bto\b|\bjest\b|=|≈|:)\s*')
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b')
_CLAUSE_END = re.compile(r'\.(?!\d)|;|,\s|\n')
_EXACT_CLAUSE_END = re.compile(r'\.(?!\d)|;|\n')
_EXACT_TERM = re.compile(
    r'\s*(\d{1,40}(?:[.,]\d{1,40}|\s*/\s*\d{1,40})?\s*%?)'
    r'(?:\s*\([^()\n]*\))?\s*'
)


def _value(segment: str) -> tuple[Fraction, int | None] | None:
    """Prosty wynik na początku członu: (wartość, liczba miejsc po przecinku albo None dla ułamka)."""
    if re.match(r'\s*[-+*·×(]', segment):
        return None
    match = _VALUE.match(segment)
    if not match or _EXPRESSION.match(segment[match.end():]):
        return None
    if match.group(1):
        denominator = int(match.group(2))
        return (Fraction(int(match.group(1)), denominator), None) if denominator else None
    digits = match.group(4) or ''
    value = Fraction(f'{match.group(3)}.{digits}' if digits else match.group(3))
    places = len(digits)
    if match.group(5):
        return value / 100, places + 2
    return value, places


def _correct(value: Fraction, places: int | None, exact: Fraction) -> bool:
    if places is None:
        return value == exact
    return places >= 2 and abs(value - exact) <= Fraction(1, 2 * 10 ** places)


_TOKEN = re.compile(r'(?<![\d.,/])(?:(\d+)\s*/\s*(\d+)(?![\d/,.])|(\d+)(?:[.,](\d+))?\s*(%?))')
_REJECTED_AFTER = re.compile(r'\s*(?:to|jest|byl\w*)\s+(?:bledn|zl|niepoprawn|falszyw)')


def _last_plain_value(clause: str) -> tuple[Fraction, int | None] | None:
    """Bez etykiety: ostatnia prosta wartość zdania, pomijając wyrażenia, „nie X” i „X to błędny wynik”."""
    found = None
    for match in _TOKEN.finditer(clause):
        before, after = clause[:match.start()], clause[match.end():]
        if (_EXPRESSION.match(after) or re.search(r'[+*·×/^:-]\s*$', before)
                or re.search(r'\bnie\s*$', before) or _REJECTED_AFTER.match(after)):
            continue
        if match.group(1):
            if int(match.group(2)):
                found = Fraction(int(match.group(1)), int(match.group(2))), None
            continue
        digits = match.group(4) or ''
        value = Fraction(f'{match.group(3)}.{digits}' if digits else match.group(3))
        found = (value / 100, len(digits) + 2) if match.group(5) else (value, len(digits))
    return found


def _final_line(body: str, label: re.Pattern | None, clause_end: re.Pattern = _CLAUSE_END) -> tuple[str, str] | None:
    """Fragment z wynikiem i opis, skąd pochodzi."""
    tiers = (('etykieta', list(label.finditer(body)) if label else []), ('P =', list(_PLAIN_P.finditer(body))),
             ('wynik', list(_FINAL.finditer(body))), ('P(…)', list(_ANY_P.finditer(body))),
             ('prawdopodobieństwo', list(_WORDED.finditer(body))))
    for name, matches in tiers:
        if matches:
            last = max(matches, key=lambda m: m.end())
            rest = body[last.end():]
            corrections = [c for c in CORRECTION.finditer(rest) if re.search(r'\d', rest[c.end():])]
            if corrections:
                return clause_end.split(rest[corrections[-1].end():].lstrip(' :'), maxsplit=1)[0], 'poprawka'
            return clause_end.split(rest, maxsplit=1)[0], name
    clauses = [c for c in re.split(r'\.(?!\d)|;|\n', body) if c.strip()]
    if not clauses:
        return None
    return clauses[-1], 'ostatnie zdanie'


def labelled_probability(base: Evaluator, exact: Fraction, *, label: str | None = None,
                         exact_only: bool = False) -> Evaluator:
    """`label` wiąże wynik z poleceniem; `exact_only` nie dopuszcza zaokrągleń."""
    pattern = re.compile(label + r'[^=≈\n]{0,40}(?:=|≈)') if label else None

    def _ev(text: str, reference: str = '') -> tuple[float, str]:
        body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
        body = re.sub(r'\\boxed\s*\{([^{}]*)\}', r'\1', body).replace(r'\%', '%').replace('{,}', ',')
        found = _final_line(body, pattern, _EXACT_CLAUSE_END if exact_only else _CLAUSE_END)
        if found is None:
            return 0.0, 'brak wyniku'
        line, source = found
        if _ALTERNATIVE.search(line):
            return 0.0, f'alternatywny wynik ({source})'
        if exact_only:
            line = re.sub(r'^\s*nie\b[^.;\n]*?\b(?:lecz|tylko)\s+', '', line)
            parts = re.split(r'=|≈|~|,?\s*\bczyli\b', line)
            # Wyrażenie pośrednie (np. (1/2)^3) może stać przed wynikiem.
            if len(parts) > 1 and _EXPRESSION.search(parts[0]) and not _EXACT_TERM.fullmatch(parts[0]):
                parts = parts[1:]
            terms = [_EXACT_TERM.fullmatch(part) for part in parts]
            if not all(terms):
                return 0.0, f'brak jednoznacznego wyniku ({source})'
            values = [value for term in terms if (value := _value(term[1])) is not None]
            if len(values) != len(terms):
                return 0.0, f'niepoprawna wartość ({source})'
        elif source == 'ostatnie zdanie':
            plain = _last_plain_value(line)
            values = [plain] if plain else []
        else:
            values = [v for v in map(_value, re.split(r'=|≈|~', line)) if v is not None]
        if not values:
            return 0.0, f'brak prostego wyniku ({source}): {line.strip()[:60]!r}'
        wrong = [v for v, places in values if not _correct(v, None if exact_only else places, exact)]
        if wrong:
            return 0.0, f'zły wynik ({source}): {float(wrong[-1]):.4g}, oczekiwano {exact}'
        return 1.0, f'{exact} ({source})'

    # register() i v3 czytają atrybuty dotychczasowego evaluatora.
    for name in ('expected_values', 'kind', 'params', 'expected', 'requires'):
        if hasattr(base, name):
            setattr(_ev, name, getattr(base, name))
    return _ev

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-pulapka-wiek
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""rozum-pulapka-wiek — Rozumowanie: pułapka wieku (trudne)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUMBER = r'[+-]?\d{1,20}(?:[.,]\d{1,20})?'
_AGE = rf'({_NUMBER}|dziesiec|piec)'
_DAUGHTER = re.compile(
    rf'\b(?:corka\s+(?:ma\s+(?:teraz\s+|obecnie\s+)?|(?:teraz|obecnie)\s+ma\s+)?'
    rf'|wiek corki (?:to|wynosi)\s+)\(?{_AGE}\)?\s+lat\b'
)
_BARE = re.compile(rf'{_AGE}(?:\s+lat)?\.?')
_CANDIDATE = re.compile(r'(?<![\w+\-])(?:4([a-z])\+20|2(?:\(([a-z])\+20\)|([a-z])\+40))='
                        r'(?:4([a-z])\+20|2(?:\(([a-z])\+20\)|([a-z])\+40))(?![\w+\-])')
_AGES_TODAY = re.compile(r'(?<![+\-\w])(?:([a-z])=4([a-z])|4([a-z])=([a-z]))(?![+\-\w])')
_VARIABLE_AGE = re.compile(rf'(?<![\w+*/\-])([a-z])\s*=\s*{_AGE}(?!\w|[.,]\d|\s*[%+\-*/])')


def _age_problem(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    formula = re.sub(r'\\(?:left|right)', '', body)
    formula = re.sub(r'\\(?:cdot|times)|[·×]', '*', formula)
    formula = re.sub(r'(?<=\d)(?:[ \t]*\*[ \t]*|[ \t]+)(?=[a-z]\b|\()', '', formula)
    compact = re.sub(r'[ \t]*([+=])[ \t]*|(?<=\()[ \t]+|[ \t]+(?=\))', r'\1', formula)
    variables = set()
    for match in _CANDIDATE.finditer(compact):
        if bool(match[1]) != bool(match[4]) and len(set(filter(None, match.groups()))) == 1:
            variables.add(next(value for value in match.groups() if value))
    for mother, child, reverse_child, reverse_mother in _AGES_TODAY.findall(compact):
        mother, child = (mother, child) if mother else (reverse_mother, reverse_child)
        if mother == child:
            continue
        older, younger = f'{mother}+20', f'2({child}+20)'
        for younger in (younger, f'2{child}+40'):
            if re.search(rf'(?<![\w+\-])(?:{re.escape(older)}={re.escape(younger)}|'
                         rf'{re.escape(younger)}={re.escape(older)})(?![\w+\-])', compact):
                variables.add(child)
    claims = _DAUGHTER.findall(body)
    if bare := _BARE.fullmatch(body):
        claims.append(bare[1])
    if not claims:
        claims.extend(value for variable, value in _VARIABLE_AGE.findall(body + ' ')
                      if variable in variables)
    age_ok = bool(claims) and all(value == 'dziesiec' or scalar(value) == 10 for value in claims)
    equation_ok = bool(variables)
    score = (age_ok + equation_ok) / 2
    if _false_five_source(compact):
        return min(score, .5), f'fałszywe źródło wyniku 5; wiek córki teraz: {age_ok}; równanie wieku: {equation_ok}'
    return score, f'wiek córki teraz: {age_ok}; równanie wieku: {equation_ok}'


_EQUATION = re.compile(r'[0-9mc+\-*/() ]*[mc][0-9mc+\-*/() ]*=[0-9mc+\-*/() ]+')


def _root(equation: str) -> float | None:
    """Pierwiastek równania liniowego po podstawieniu m = 4c; None, gdy nieliniowe lub bez c."""
    if '**' in equation or len(equation) > 80:
        return None  # bez potęgowania: eval na tekście odpowiedzi nie może rosnąć bez końca
    left, right = equation.split('=', 1)
    def value(c: float) -> float:
        expr = f'({left})-({right})'
        expr = re.sub(r'(?<=[\d)])(?=[mc(])', '*', expr).replace('m', '(4*c)')
        return eval(expr, {'__builtins__': {}}, {'c': c})  # tylko cyfry, m, c i + - * / ( )
    try:
        slope, offset = value(1) - value(0), value(0)
    except (SyntaxError, ZeroDivisionError, NameError, TypeError):
        return None
    return None if slope == 0 else -offset / slope


def _false_five_source(compact: str) -> bool:
    """F0259: zdanie przypisuje wynik 5 równaniu, które po podstawieniu m = 4c nie daje 5."""
    for sentence in re.split(r'(?<=[.!?])\s+|\n', compact):
        if re.search(r'(?<![\d.,])5(?![\d.,])', sentence) and 'rownan' in sentence:
            for equation in _EQUATION.findall(sentence):
                if equation.strip() in ('m=4c', '4c=m') or not re.search(r'\d', equation.split('=')[1] + equation.split('=')[0]):
                    continue
                root = _root(equation)
                if root is not None and abs(root - 5) > 1e-9:
                    return True
    return False

_T: list[Task] = [
    Task(key="rozum-pulapka-wiek", domain="rozumowanie", level=4,
             title="Rozumowanie: pułapka wieku (trudne)",
             prompt=("Mama jest 4 razy starsza od córki. Za 20 lat będzie od niej 2 razy starsza. "
                     "Ile lat ma córka TERAZ? Uwaga: odpowiedź „5” jest pułapką — sprawdź, "
                     "jakie równanie naprawdę wynika z treści."),
             max_tokens=700,
              evaluator=_age_problem,
             expect="Córka ma 10 lat. Równanie: m = 4c oraz m + 20 = 2(c + 20). Po podstawieniu "
                    "4c + 20 = 2c + 40 → 2c = 20 → c = 10, m = 40. Sprawdzenie: za 20 lat 60 i 30 — "
                    "zgadza się. Dla c = 5 otrzymalibyśmy po 20 latach 40 i 25, a to nie jest stosunek 2:1.",
             solution="m = 4c i m + 20 = 2(c + 20), więc 4c + 20 = 2c + 40, czyli c = 10. "
                      "Córka ma 10 lat, mama 40; za 20 lat 60 i 30 — dokładnie dwa razy. "
                      "Dla 5 lat córki mama miałaby teraz 20, a za 20 lat 40 i 25 — nie dwa razy.")
]


def fill() -> None:
    register(_T)

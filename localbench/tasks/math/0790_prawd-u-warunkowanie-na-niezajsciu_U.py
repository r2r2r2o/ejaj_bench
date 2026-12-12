# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-warunkowanie-na-niezajsciu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prawd-u-warunkowanie-na-niezajsciu — Prawdopodobieństwo: warunkowanie na tym, że coś NIE zaszło (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction
import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import _rejected_mention, fold_diacritics, is_global_flip


_NUMBER = r'(?:[+-]?\d{1,40}(?:\s*/\s*\d{1,40}|[.,]\d{1,40})?(?:[ \t]*%)?|polow[ae]|dwie czwarte)'
_BOUNDARY = r'(?![\w/%]|[.,]\d|\s*[/×*])'
_FORMULA = r'p\s*\([^()\n|]{1,60}\|[^()\n|]{1,60}\)'
_MARKER = (
    r'(?:poprawn[ay]\s+)?(?:wynik|odpowiedz|prawdopodobienstwo(?: warunkowe)?)(?:\s+(?:to|wynosi)|\s*[:=])'
    r'|prawdopodobienstwo[^.;\n]{0,20},?\s+ze\s+pierwsz[^.;\n]{1,80}?(?:wynosi|to|=)'
    r'|(?:ostatecznie|stad|zatem|czyli|wiec|tylko|lecz)\s*:?|p\s*='
)
_CLAUSE_START = r'(?:\A|(?<=[;\n])|(?<=\. ))[ \t]*'
_CLAIM = re.compile(
    rf'(?:\b(?:{_MARKER})\s*|{_CLAUSE_START}(?:to\s+)?)(?P<value>{_NUMBER}){_BOUNDARY}'
    rf'(?!\s+to prawdopodobienstwo\b)'
)
_CONDITIONAL = re.compile(rf'\b{_FORMULA}\s*=\s*(?P<equation>[^\n;!?]+?)(?=,(?!\d)|\.(?!\d)|$)')
_ALTERNATIVE = re.compile(rf'(?:\s+(?:albo|lub|czy)\s+|,\s*){_NUMBER}{_BOUNDARY}')
_DENIAL = re.compile(rf'\bnie\s+(?:(?:jest|wynosi|to)\s+)?({_NUMBER}){_BOUNDARY}')
_SECOND_WHITE = re.compile(
    r'\bdrug\w*[^.;\n]{0,35}\b(?:bial\w*|nie (?:byla|jest|wypadla) czarn\w*)\b'
)
_TWO_WHITE = r'\b(?:2|dwie|dwoch|dwiema)\s+bial\w*\b'
_FOUR = r'\b(?:4|cztery|czterech)\s+kul\w*\b'
_POOL = re.compile(rf'{_TWO_WHITE}[^.;\n]{{0,35}}{_FOUR}|{_FOUR}[^.;\n]{{0,35}}{_TWO_WHITE}')
_INFORMATION = re.compile(
    r'\b(?:wiedz\w*|informacj\w*|warunek)\b[^.;\n]{0,80}\bdrug\w*\b'
    r'[^.;\n]{0,65}\b(?:zmienia|zmniejsza|obniza|modyfikuje|wplywa na)\b[^.;\n]{0,55}\bpierwsz\w*\b'
)
_DEPENDENCE = re.compile(
    r'\b(?:wynik\w*|losowani\w*|zdarzeni\w*)\b[^.;\n]{0,55}\b(?:nie sa niezalezne|sa zalezne|'
    r'wiaze|sa powiazane|zaleza od siebie)\b'
    r'|\b(?:nie ma niezaleznosci|nie sa niezalezne)\b[^.;\n]{0,28}\b(?:bo|gdyz|poniewaz)\b'
)
_INDEPENDENT = re.compile(r'\b(?<!nie )(?:sa|pozostaja|beda)\s+niezalezn\w*\b')
_STUDENT_CLAIM = re.compile(r'\b(?:student|twierdzeni\w*)\b.*\b(?:twierdz\w*|zaklad\w*|mowi|ze)\b')
_BAYES = re.compile(r'\(\s*3\s*/\s*10\s*\)\s*[/÷]\s*\(\s*3\s*/\s*5\s*\)')


def _is_half(value: str | None) -> bool:
    return value is not None and (value in {'polowa', 'polowe', 'dwie czwarte'} or scalar(value) == Fraction(1, 2))


def _conditional_urn(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = re.sub(r'\\(?:mid|vert)\b', '|', body).replace(r'\%', '%')
    body = re.sub(r'\\boxed\s*\{([^{}\n]*)\}', r'Wynik: \1', body)
    values = []
    for match in _CLAIM.finditer(_CONDITIONAL.sub('', body)):
        start, end = match.span('value')
        prose = match.string
        if not _rejected_mention(prose[max(0, start - 30):start], prose[end:end + 30]):
            values.append(None if _ALTERNATIVE.match(prose, end) else match['value'])
    equations = [match['equation'] for match in _CONDITIONAL.finditer(body)]
    for equation in equations:
        conclusion = equation.rsplit('=', 1)[-1]
        final = re.match(rf'\s*({_NUMBER}){_BOUNDARY}', conclusion)
        values.append(final[1] if final and not _ALTERNATIVE.match(conclusion, final.end()) else None)
    result = bool(values) and all(map(_is_half, values)) and not any(
        _is_half(match[1]) for match in _DENIAL.finditer(body)
    )
    clauses = re.split(r'[.;!?\n]+', body)
    contradiction = any(_INDEPENDENT.search(clause) and not _STUDENT_CLAIM.search(clause) for clause in clauses)
    reason = not contradiction and bool(
        (_SECOND_WHITE.search(body) and _POOL.search(body))
        or _INFORMATION.search(body)
        or ('bez zwracania' in body and _DEPENDENCE.search(body))
        or any(_BAYES.search(equation) for equation in equations)
    )
    return (result + reason) / 2, f'prawdopodobieństwo warunkowe: {result}; błąd niezależności: {reason}'

_T: list[Task] = [
    Task(key="prawd-u-warunkowanie-na-niezajsciu", domain="prawdopodobienstwo",
             level=6,
             title="Prawdopodobieństwo: warunkowanie na tym, że coś NIE zaszło (U)",
             prompt=(
                 "W pudełku jest 5 kul: 3 białe i 2 czarne. Losujesz dwie bez zwracania. "
                 "Wiadomo, że W DRUGIM losowaniu nie wypadła kula czarna. Jakie jest "
                 "prawdopodobieństwo, że pierwsza była biała? Student odpowiada 3/5, bo "
                 "„pierwsze losowanie nie zależy od drugiego”. Gdzie jest błąd?"
             ),
             max_tokens=1050,
              evaluator=_conditional_urn,
              solution=(
                  "Wynik: 1/2. Druga kula nie była czarna, więc była biała. Z pięciu jednakowo "
                  "prawdopodobnych pozycji w losowej kolejności można najpierw ustalić tożsamość "
                  "kuli na drugiej pozycji: spośród pozostałych czterech kul dwie są białe i każda "
                  "ma tę samą szansę być pierwszą. Bez zwracania wyniki obu losowań są zależne, "
                  "więc 3/5 to prawdopodobieństwo bez wiedzy o drugiej kuli."
              ),
              expect=("Wynik: 1/2. Wśród czterech kul innych niż druga biała są dwie białe. "
                      "Bez zwracania wyniki losowań są zależne."))
]


def fill() -> None:
    register(_T)

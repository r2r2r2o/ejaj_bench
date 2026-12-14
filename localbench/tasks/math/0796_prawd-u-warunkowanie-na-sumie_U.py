# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-warunkowanie-na-sumie
# verifier_kind=consistency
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
"""prawd-u-warunkowanie-na-sumie — Prawdopodobieństwo: dwa rzuty i ta sama suma (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_ANSWER = re.compile(
    r'\bp\s*(?:\([^)\n]*\|[^)\n]*(?:8|sum\w*)[^)\n]*\))?\s*[:=]\s*|'
    r'\b(?:wynik|(?:poprawna\s+)?odpowiedz)\s*(?:[:=]|\b(?:to|wynosi)\b)\s*'
)
_CONCLUSION = re.compile(r'\b(?:stad|zatem|czyli|otrzymujemy|daje)\s+(?=\d)')
_NUMBER = re.compile(r'\s*(\d{1,40}(?:\s*/\s*\d{1,40}|[.,]\d{1,40})?\s*%?)')
_VALUE_END = re.compile(r'\.(?!\d)|[;!?]|\n')
_DIVISION = re.compile(r'\(?\s*1\s*/\s*36\s*\)?\s*[/÷]\s*\(?\s*5\s*/\s*36\s*\)?')
_AMBIGUOUS = re.compile(r'\b(?:lub|albo|czy|ewentualnie)\b')
_PAIR = re.compile(r'\(\s*([1-6])\s*[,;]\s*([1-6])\s*\)')
_SUM_EIGHT_PAIRS = {(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)}


def _conditional_result(body: str) -> bool:
    labels = list(_ANSWER.finditer(body))
    markers = labels or list(_CONCLUSION.finditer(body))
    if not markers:
        return scalar(body.strip().removesuffix('.')) == Fraction(1, 5)
    remainder = body[markers[-1].end():]
    correction = list(CORRECTION.finditer(remainder))
    if correction:
        remainder = remainder[correction[-1].end():]
    field = _VALUE_END.split(remainder.lstrip(), maxsplit=1)[0]
    field = re.split(r',\s+czyli\s+(?:wiecej|mniej)\b', field, maxsplit=1)[0]
    if _AMBIGUOUS.search(field):
        return False
    fields = field.split('=')
    if len(fields) > 1 and _DIVISION.fullmatch(fields[0].strip()):
        fields = fields[1:]
    for member in fields:
        token = _NUMBER.match(member)
        if not token or scalar(token[1]) != Fraction(1, 5):
            return False
        suffix = member[token.end():]
        if not re.match(r'\s*(?:$|[—–]|,\s*(?:a\s+nie|czyli)\b|\b(?:w\s+przestrzeni|względem|wzgledem)\b)', suffix):
            return False
    return bool(fields)


def _conditional_dice(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\mid', '|').replace(r'\left', '').replace(r'\right', '')
    body = body.replace(r'\%', '%').replace('{,}', ',').replace(r'\ ', ' ')
    body = re.sub(r'\\text\s*\{([^{}]*)\}', r'\1', body)
    body = re.sub(r'\\(?:boxed|fbox)\s*\{\s*([^{}\n]+)\s*\}', r'; wynik: \1', body)
    sum_eight = re.search(
        r'\bsum\w*\s*(?:(?:wynos\w*|oczek|rown\w*|=)\s*){0,3}8\b'
        r'|\b(?:sum|par)\w*[^.!?;\n]{0,45}\b(?:daj\w*|sumuj\w*)\s+(?:do\s+)?8\b', body,
    )
    five = re.search(
        r'\b(?:5|piec(?:iu|oma)?)\s+(?:(?:mozliw|rownoprawdopodobn|uporzadkowan)\w*\s+){0,3}'
        r'(?:par\w*|wynik\w*|mozliwosc\w*|przypadk\w*)\b|\bpar\w*[^.!?;\n]{0,36}\b(?:jest|to)\s+piec\b',
        body,
    )
    one = re.search(
        r'\btylko\s+(?:para\s+)?(?:\(\s*3\s*[,;]\s*5\s*\)|druga\s+z\s+tych\s+par)|'
        r'\b(?:jedna|1)\s+(?:z\s+pieciu|(?:korzystn\w*\s+)?par\w*)\b|'
        r'\b(?:jest\s+)?tylko\s+jedna\b[^.;!?\n]{0,20}\(\s*3\s*[,;]\s*5\s*\)|'
        r'\b(?:trojk\w*|3)\s+na\s+pierwszej\s+kostce\s+wystepuje\s+tylko\s+w\s+parze',
        body,
    )
    denied = re.search(r'\(\s*3\s*[,;]\s*5\s*\)\s+nie\s+(?:jest\s+korzystna|spelnia)', body)
    pairs = {(int(m[1]), int(m[2])) for m in _PAIR.finditer(body)}
    uniform = re.search(r'\bpierwsza\s+kostka\b[^.;\n]{0,35}\bjednostajn\w*\s+na\s*'
                        r'\{?\s*2\s*,\s*3\s*,\s*4\s*,\s*5\s*,\s*6\s*\}?', body)
    joint = re.search(r'\b(?:wspoln\w*|przecieci\w*|laczn\w*)[^.!?;\n]{0,40}\b1\s*/\s*36\b', body)
    event = re.search(r'\bsum\w*[^.!?;\n]{0,25}\b5\s*/\s*36\b', body)
    divide = re.search(r'\b(?:dziel\w*|iloraz\w*)\b', body)
    counting = bool(sum_eight and not denied and (uniform or (one and (five or pairs == _SUM_EIGHT_PAIRS))))
    bayes = bool(_DIVISION.search(body) or (joint and event and divide))
    result = _conditional_result(body)
    if re.search(r'\bstudent\s+ma\s+racje(?!\s*,?\s*(?:ze|co\s+do\s+niezaleznosci))', body):
        result = False
    contradiction = re.search(
        r'\b(?:druga kostka|rzut druga kostka)\s+nie ma znaczenia\b|'
        r'\b(?:rzuty|kostki)\s+(?:pozostaja|nadal sa)\s+niezalezne\s+(?:po|przy)\s+warunkowaniu', body,
    )
    score = 0.5 * result + 0.5 * (counting or bayes)
    detail = f'wynik={result} | zliczanie={counting} | iloraz={bayes}'
    if contradiction:
        return min(score, 0.75), detail + ' | błędny wniosek o warunkowaniu'
    return score, detail

_T: list[Task] = [
    Task(key="prawd-u-warunkowanie-na-sumie", domain="prawdopodobienstwo",
             level=6,
             title="Prawdopodobieństwo: dwa rzuty i ta sama suma (U)",
             prompt=(
                 "Rzucasz niezależnie dwiema uczciwymi sześciennymi kostkami. Wiadomo, że suma oczek wynosi 8. "
                 "Student twierdzi, że prawdopodobieństwo trójki na pierwszej kostce wynosi 1/6, bo rzuty są "
                 "niezależne. Oceń twierdzenie, podaj prawdopodobieństwo i uzasadnij wynik."
             ),
             max_tokens=1050,
              evaluator=_conditional_dice,
             solution=(
                 "Poprawna odpowiedź to 1/5, a nie 1/6. Rzuty są niezależne, ale WARUNKOWANIE "
                 "na SUMIE wiąże je ze sobą: informacja „suma = 8” zmienia rozkład pierwszej "
                 "kostki. Par dających sumę 8 jest PIĘĆ: (2, 6), (3, 5), (4, 4), (5, 3), (6, 2). "
                 "Par z pierwszą kostką równą 3 jest tylko jedna: (3, 5). Stąd 1 / 5 = 0,2 — "
                 "uwaga, bo w rachunkach pojawiają się trzy różne liczby: 5/36 to "
                 "prawdopodobieństwo zdarzenia warunkującego (suma = 8) względem WSZYSTKICH 36 "
                 "par, 1/36 to P(pierwsza = 3 ORAZ suma = 8), a 1/5 to WARUNKOWE "
                 "prawdopodobieństwo przy założeniu sumy. Poprawnie: "
                 "P(pierwsza = 3 | suma = 8) = (1/36) / (5/36) = 1/5 = 0,2, czyli WIĘCEJ niż "
                 "1/6 ≈ 0,167. Intuicja: wiedząc, że suma jest 8, wiemy, że pierwsza kostka "
                 "nie może być 1 (bo wtedy druga musiałaby być 7), więc każdy z pięciu "
                 "pozostałych wyników jest „bardziej prawdopodobny”. Wniosek ogólny: "
                 "niezależność rzutów nie oznacza, że WARUNKOWANIE na zdarzeniu złożonym nic "
                 "nie zmienia — wzór P(A|B) = P(A) zachodzi tylko dla zdarzeń niezależnych, a "
                 "„suma = 8” zależy od obu rzutów naraz."
             ),
             expect="Prawidłowy wynik: 1/5, nie 1/6. Liczenie: wszystkie pięć par dających sumę 8 — (2,6), (3,5), (4,4), (5,3), (6,2) — to pięć równoprawdopodobnych przypadków; jedna z pięciu par jest korzystna: (3,5). Iloraz prawdopodobieństw (1/36) / (5/36) = 1/5, mimo że rzuty są niezależne — warunkowanie na sumie wiąże je ze sobą.")
]


def fill() -> None:
    register(_T)

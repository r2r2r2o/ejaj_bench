# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-zero-jedynka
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prob-zero-jedynka — Edge case: prawdopodobienstwo 0 i 1

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_ZERO = r'(?:\b0(?![.,]\d|[/\d])\b|\bzero\b)'
_VALUE = r'[+-]?\d+(?:[.,]\d+)?(?:\s*/\s*\d+)?'
_EMPTY = r'(?:zbior\w*\s+pust\w*|pust\w*\s+zbior\w*|zdarzeni\w*\s+pust\w*|∅)'
_CONCLUSION = re.compile(
    r'^(?:odpowiedz\s*:\s*)?nie(?:\s*[,.;:—–-]|\s*$|\s+(?:kazde|jest\s+niemozliwe)\b)|'
    rf'{_ZERO}[^.;!?]{{0,50}}\bnie\s+(?:oznacza|implikuje|musi\s+byc)\s+'
    r'(?:zdarzeni\w*\s+)?(?:niemozliw\w*|zbior\w*\s+pust\w*)|'
    r'\bzero\s+prawdopodobienstwa\s+to\s+nie\s+niemozliwosc'
)
_CONTRADICTION = re.compile(
    rf'^(?:odpowiedz\s*:\s*)?tak\b|'
    rf'(?<!\bnie kazde )\bzdarzeni\w*\s+o\s+prawdopodobienstwie\s+{_ZERO}\s+'
    r'(?:zawsze\s+)?(?:jest|sa|musi\s+byc|musza\s+byc)\s+niemozliw\w*\b(?!\s+(?:tylko|jedynie)\b)|'
    rf'(?:\bzero\s+prawdopodobienstwa|\bprawdopodobienstwo\s+{_ZERO})\s+'
    r'(?:oznacza|to)\s+niemozliwosc\b'
)
_CONTINUOUS = re.compile(r'\b(?:ciagl\w*|jednostajn\w*|normaln\w*|uniform\w*)\b')
_NUMERIC_POINT = re.compile(rf'(?:\b[a-z]\s*=\s*|\bdokladnie\s+|\btrafienie\s+w\s+)({_VALUE})')
_POINT = re.compile(
    r'\b(?:(?:jedn\w*|pojedyncz\w*|kazd\w*)\s+(?:punkt\w*|wartosc\w*)|'
    r'konkretn\w*\s+wartosc\w*|singleton\w*)\b'
)
_MEASURE = re.compile(
    rf'\b(?:prawdopodobienstw\w*|miar\w*|szans\w*)[^.;!?]{{0,30}}{_ZERO}|'
    rf'\bp\s*\([^)]*\)\s*=\s*{_ZERO}|\bzerow\w*\s+(?:miar\w*|prawdopodobienstw\w*)\b'
)
_UNIFORM_INTERVAL = re.compile(
    r'\bjednostajn\w*\b[^.;!?()\[\]]{0,30}'
    r'([\[(])\s*([+-]?\d+(?:\.\d+)?)\s*[,;]\s*([+-]?\d+(?:\.\d+)?)\s*([\])])'
)
_POSSIBLE_POINT = re.compile(
    r'\b(?:jest\s+mozliw\w*|nie\s+jest\s+niemozliw\w*|mozna\s+(?:wylosowac|trafic))\b'
)
_IMPOSSIBLE_POINT = re.compile(
    r'\bnie\s+(?:jest\s+mozliw\w*|mozna\s+(?:wylosowac|trafic))\b|'
    r'(?<!\bnie )\bjest\s+niemozliw\w*\b'
)
_DISTINCTION = re.compile(
    rf'\bniemozliw\w*(?:\s+zdarzeni\w*)?\s*(?:jest\b|to\b|=|:)\s*(?:zdarzeni\w*\s+)?{_EMPTY}|'
    rf'{_EMPTY}\s+(?:to\b|jest\b|oznacza\b)\s+(?:zdarzeni\w*\s+)?niemozliw\w*|'
    rf'(?:\bzdarzeni\w*\s+niemozliw\w*|{_EMPTY})\s+nie\s+zawiera\s+zadn\w*\s+wynik\w*'
)


def _outside_uniform_interval(body: str, point: re.Match[str] | None) -> bool:
    interval = _UNIFORM_INTERVAL.search(body)
    if not interval or not point:
        return False
    value = scalar(point[1])
    lo, hi = scalar(interval[2]), scalar(interval[3])
    if value is None or lo is None or hi is None:
        return False
    return value < lo or value > hi or (value == lo and interval[1] == '(') or (
        value == hi and interval[4] == ')')


def _zero_event(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    body = body.replace(r'\varnothing', '∅').replace(r'\emptyset', '∅').replace('{,}', ',')
    body = re.sub(r'[„”"«»]', '', body).replace('np.', 'np')
    if _CONTRADICTION.search(body):
        return 0.0, 'błędny wniosek: zdarzenie o prawdopodobieństwie 0 może być możliwe'
    negates = bool(_CONCLUSION.search(body))
    example = False
    if _CONTINUOUS.search(body):
        sentences = re.split(r'\.(?=\s|$)|[!?;]', body.replace(r'\;', ' '))
        for sentence in sentences:
            point = _NUMERIC_POINT.search(sentence)
            if not ((point or _POINT.search(sentence)) and _MEASURE.search(sentence)):
                continue
            if _IMPOSSIBLE_POINT.search(sentence) or _outside_uniform_interval(body, point):
                continue
            example = True
            negates = negates or bool(_POSSIBLE_POINT.search(sentence))
    checks = (negates, example, bool(_DISTINCTION.search(body)))
    return sum(checks) / 3, f'wniosek / punkt rozkładu ciągłego / zbiór pusty: {checks}'

_T: list[Task] = [
    Task(key="prob-zero-jedynka", domain="prawdopodobienstwo", level=2, lang="pl", tags=["edge"],
         title="Edge case: prawdopodobienstwo 0 i 1",
         prompt=("Czy zdarzenie o prawdopodobieństwie 0 jest niemożliwe? Podaj kontrprzykład z rozkładu ciągłego "
                 "i wyjaśnij różnicę między „niemożliwe” a „prawdopodobienstwo 0”."),
         max_tokens=550,
         evaluator=_zero_event,
         expect="Nie — w rozkładzie ciągłym każdej konkretnej wartości (np. dokładnie 1,5 s) odpowiada "
                "prawdopodobienstwo 0, a zdarzenie jest możliwe. P(∅) = 0, ale nie odwrotnie; „niemożliwe” "
                "to zbiór pusty, p = 0 opisuje miarę.")
]


def fill() -> None:
    register(_T)

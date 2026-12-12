# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-past-perfect-vs-past
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-h-past-perfect-vs-past — Angielski: past perfect a zwykłe past (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_FRAME = re.compile(
    r'\bwhen\s+we\s+(?P<first>[a-z_\'’ ]{1,35})\s+at\s+the\s+cinema\s*,?\s+the\s+film\s+'
    r'(?P<second>[^.!?;"“”„\n–—:]+)'
)
_PAIR = re.compile(
    r'^\s*["“„]?(?:odpowiedz\s*:\s*)?'
    r'(?P<first>(?:[a-z]+\s+){0,2}arriv\w*)\s*(?:/|,|;)\s*'
    r'(?P<second>(?:[a-z]+\s+){0,3}start\w*(?:\s+already)?)'
    r'(?=\s*(?:[.!?;:–—"”\n]|$))'
)
_START_FORM = re.compile(r'had (?:already started|started already)')

_AROUND = r'[^.;!?\n]{0,40}?'
_ARRIVAL = (
    r'(?:we\s+(?:arriv\w*|got there|reached the cinema)|(?:our|the)\s+arrival|'
    r'przyby\w*|przyjazd\w*|przyjsci\w*|dotar\w*)'
)
_FILM_START = (
    r'(?:(?:film|movie|seans)\s+(?:\w+\s+){0,4}'
    r'(?:start\w*|began|begun|zacza\w*(?: sie)?|rozpocza\w*(?: sie)?)'
    r'|(?:poczatek|start|rozpoczecie)\s+(?:filmu|seansu))'
)
_BEFORE = r'(?:before|earlier than|przed|wczesniej niz)'
_AFTER = r'(?:after|later than|po|pozniej niz)'
_TIMELINE = re.compile(
    rf'\b{_FILM_START}\b{_AROUND}\b{_BEFORE}\b{_AROUND}\b{_ARRIVAL}\b'
    rf'|\b{_ARRIVAL}\b{_AROUND}\b{_AFTER}\b{_AROUND}\b{_FILM_START}\b'
    rf'|\b{_BEFORE}\b{_AROUND}\b{_ARRIVAL}\b\s*,\s*(?:the\s+)?{_FILM_START}\b'
    rf'|\b{_AFTER}\b{_AROUND}\b{_FILM_START}\b\s*,\s*{_ARRIVAL}\b'
)
_REVERSED = re.compile(
    rf'\b{_FILM_START}\b{_AROUND}\b{_AFTER}\b{_AROUND}\b{_ARRIVAL}\b'
    rf'|\b{_ARRIVAL}\b{_AROUND}\b{_BEFORE}\b{_AROUND}\b{_FILM_START}\b'
    rf'|\b{_AFTER}\b{_AROUND}\b{_ARRIVAL}\b\s*,\s*(?:the\s+)?{_FILM_START}\b'
    rf'|\b{_BEFORE}\b{_AROUND}\b{_FILM_START}\b\s*,\s*{_ARRIVAL}\b'
)
_ANCHOR = re.compile(
    rf'\b(?:past simple|{_ARRIVAL})\b{_AROUND}\b(?:reference point|punkt\w* odniesienia|moment\w* odniesienia)\b'
)
_PRIOR_TENSE = re.compile(
    rf'\b(?:past perfect|czas zaprzeszl\w*)\b{_AROUND}\b(?:earlier|prior|wczesni\w*|uprzedni\w*)\b'
)
_ALREADY_ALWAYS = re.compile(
    r'\balready\b[^.;!?\n]{0,30}\b(?:always|zawsze)\b[^.;!?\n]{0,30}'
    r'\b(?:requires?|wymaga|wymusza)\b[^.;!?\n]{0,30}\b(?:past perfect|czas zaprzeszl\w*)\b'
)


def _past_forms(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    frames = list(_FRAME.finditer(body))
    pair = _PAIR.match(body)
    if pair:
        frames.append(pair)
    bare = body.strip(' \t\n."“”„')
    first = all(match['first'].strip() == 'arrived' for match in frames) if frames else bare == 'arrived'
    second = all(
        _START_FORM.fullmatch(re.split(r'\s+(?:because|since)\s+', match['second'], maxsplit=1)[0].strip())
        for match in frames
    ) if frames else bool(_START_FORM.fullmatch(bare))
    order = _TIMELINE.search(body) or (_ANCHOR.search(body) and _PRIOR_TENSE.search(body))
    reason = bool(order and not (_REVERSED.search(body) or _ALREADY_ALWAYS.search(body)))
    return (int(first) + int(second) + int(reason)) / 3, (
        f'arrive: {first}; already/start: {second}; kolejność zdarzeń: {reason}'
    )

_T: list[Task] = [
    Task(key='en-h-past-perfect-vs-past', domain='angielski', level=4, tags=["edge"],
             title='Angielski: past perfect a zwykłe past (H)',
             prompt='Uzupełnij: „When we ___ (arrive) at the cinema, the film ___ (already / start).” Wyjaśnij, dlaczego jeden czasownik wymaga innej formy niż drugi.',
             max_tokens=900,
              evaluator=_past_forms,
              solution=('„When we arrived at the cinema, the film had already started.” '
                        'Past simple podaje przeszły punkt odniesienia: nasze przybycie. '
                        'Film zaczął się przed naszym przybyciem, więc past perfect (had + imiesłów) '
                        'pokazuje wcześniejsze zdarzenie. O doborze formy decyduje ta relacja czasowa; '
                        'samo „already” nie wymusza past perfect.'),
              expect='arrived / had already started — film zaczął się przed naszym przybyciem, stąd past perfect.')
]


def fill() -> None:
    register(_T)

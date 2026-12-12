# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-wiedza-o-wiedzy
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""logika-u-wiedza-o-wiedzy — Logika: kapelusze i wiedza o wiedzy (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_FIRST = r'(?:pierwsz\w*|1)'
_SECOND = r'(?:drug\w*|2)'
_THIRD = r'(?:trzec\w*|3)'
_THIRD_ACTOR = r'(?:trzeci(?: medrzec)?|3)'
_WHITE = r'bial\w*'
_NONWHITE = rf'(?:niebial\w*|inn\w*\s+niz\s+{_WHITE})'
_WRONG_COLOR = rf'(?:{_NONWHITE}|czerwon\w*|czarn\w*|niebiesk\w*|zielon\w*|szar\w*)'
_KNOWS = r'(?:wiedzialby|wywnioskowalby|znalby|rozpoznalby|mialby pewnosc)'
_OWN_WHITE = (
    rf'(?:ze\s+(?:sam\s+)?ma\s+(?:kapelusz\s+)?{_WHITE}'
    rf'|ze\s+(?:(?:sam\w*|jego)\s+)?wlasn\w*\s+(?:kapelusz\s+)?jest\s+{_WHITE}'
    rf'|(?:swoj\w*|wlasn\w*)\s+(?:kapelusz\s+)?{_WHITE})'
)
_CONDITION = re.compile(r'\b(?:gdyby|jesli|jezeli|zakladajac|przy zalozeniu)\b')
_GROUP = re.compile(r'\b(?:co najmniej|przynajmniej|jeden z)\b')
_FIRST_RULE = re.compile(
    rf'\b{_FIRST}\s+(?:widzia\w*|zobacz\w*)\s+(?:dwa|dwoch|oba|2)\s+'
    rf'(?:kapelusz\w*\s+)?{_NONWHITE}\b.*?\b{_KNOWS}\b.*?\b{_OWN_WHITE}\b'
)
_FIRST_FILTER = re.compile(
    rf'\b(?:co najmniej|przynajmniej)\s+jeden\s+z\s+(?:medrcow\s+)?'
    rf'{_SECOND}\s+(?:i|lub)\s+{_THIRD}\s+(?:ma|musi miec|jest)\s+{_WHITE}\b'
)
_THIRD_NONWHITE = re.compile(
    rf'\b(?:{_THIRD_ACTOR}\s+(?:ma|mial\w*)\s+(?:kapelusz\s+)?{_NONWHITE}'
    rf'|kapelusz\s+{_THIRD}\s+(?:jest|byl\w*)\s+{_NONWHITE})\b'
)
_SECOND_INFERENCE = re.compile(
    rf'\b{_SECOND}\s+(?:{_KNOWS}\b.*?\b{_OWN_WHITE}|musialby miec\s+{_WHITE})\b'
)
_COLOR = re.compile(
    rf'\b(?:{_THIRD_ACTOR}\s+(?:ma|musi miec|nosi|(?:wie|wnioskuje|wywnioskowal),?\s+ze\s+'
    rf'(?:ma|jego kapelusz jest))'
    rf'|kapelusz\s+{_THIRD}\s+(?:jest|musi byc))\s+'
    rf'(?:(?:kolor|kapelusz)\s+)?(?P<color>{_WRONG_COLOR}|{_WHITE})\b'
)


def _hats(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = [re.sub(r'\s+', ' ', part.strip()) for part in re.split(r'[.;!?\n]+', body)]
    first = any(_FIRST_RULE.search(clause) or _FIRST_FILTER.search(clause) for clause in clauses)
    second = any(
        _CONDITION.search(clause) and _THIRD_NONWHITE.search(clause) and _SECOND_INFERENCE.search(clause)
        for clause in clauses
    )
    colors = [
        match['color'] for clause in clauses for match in _COLOR.finditer(clause)
        if not _CONDITION.search(clause[:match.start()])
        and not _GROUP.search(clause[:match.start()].rsplit(',', 1)[-1])
    ]
    conclusion = bool(colors) and all(color.startswith('bial') for color in colors)
    return (int(first) + int(second) + int(conclusion)) / 3, (
        f'pierwsze wykluczenie: {first}; wniosek drugiego w hipotezie: {second}; biały kapelusz trzeciego: {conclusion}'
    )

_T: list[Task] = [
    Task(key="logika-u-wiedza-o-wiedzy", domain="logika",
             level=6,
             title="Logika: kapelusze i wiedza o wiedzy (U)",
             prompt=(
                 "Trzej mędrcy mają kapelusze — wiadomo, że co najmniej jeden jest biały, a "
                 "każdy widzi kapelusze pozostałych, ale nie swój. Pytani po kolei, czy wiedzą, "
                 "jaki mają kolor, pierwszy mówi „nie wiem”, drugi mówi „nie wiem”, a trzeci "
                 "mówi „wiem”. Wyjaśnij, co dokładnie pozwoliło trzeciemu wywnioskować kolor."
             ),
             max_tokens=1050,
              evaluator=_hats,
             solution=(
                 "GDYBY pierwszy widział DWA NIEBIAŁE kapelusze, wiedziałby OD RAZU, "
                 "że sam ma biały. Jego odpowiedź „nie wiem” wyklucza taki układ. "
                 "Gdyby trzeci miał niebiały kapelusz, drugi wywnioskowałby z pierwszej "
                 "odpowiedzi, że jego własny jest biały. Skoro drugi NIE WIEDZIAŁ, "
                 "trzeci ma biały kapelusz. To wnioskowanie wykorzystuje WSPÓLNĄ wiedzę "
                 "i obserwowanie tego, co wiedzą pozostali."
             ),
              expect=("Pierwsze „nie wiem” wyklucza dwa niebiałe kapelusze u drugiego i trzeciego. "
                      "Gdyby trzeci miał niebiały kapelusz, drugi wiedziałby, że ma biały. "
                      "Skoro drugi nie wiedział, trzeci ma biały kapelusz."))
]


def fill() -> None:
    register(_T)

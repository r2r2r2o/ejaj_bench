# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-falsyfikacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""log-falsyfikacja — Logika: co falsyfikuje twierdzenie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_CHOICE = r'(?:\(([a-d])\)|([a-d])(?:\s*[).:\-–—]|(?=\s|$)))'
_LABEL = r'(?:odpowiedz(?:\s+(?:ostateczn\w*|poprawn\w*))?|(?:poprawn\w*|ostateczn\w*)\s+odpowiedz|wybieram|wybor)'
_OPTION_LABEL = r'(?:opcja|wariant)'
_INITIAL = re.compile(rf'^(?:(?:{_LABEL}|{_OPTION_LABEL})\s*[:=]?\s*)?{_CHOICE}')
_EXPLICIT = re.compile(rf'\b{_LABEL}\s*[:=]?\s*{_CHOICE}')
_ALTERNATIVE = re.compile(rf'^(?:,?\s*(?:i|lub|albo|oraz)\s+|[,/]\s*){_CHOICE}')
_DISTRACTOR = re.compile(rf'(?<!\w)(?:{_OPTION_LABEL}\s+[b-d]\b[).:]?|\([b-d]\)|[b-d][).:])(?=\W|$)')
_SWAN = r'\blabedz\w*\b'
_COLOR = r'(?:czarn\w*|niebial\w*|(?:inn\w*\s+(?:kolor\w*\s+)?niz)\s+bial\w*)'
_NOT_WHITE = r'nie\s+(?:jest|byl\w*)\s+bial\w*'
_PLUMAGE = r'(?:(?:ma|mial\w*)\s+(?:czarn\w*|ciem\w*|niebial\w*)\s+(?:upierzeni\w*|pior\w*))'
_COLOR_END = r'(?=\s*(?:$|[,.;!?—–:-]|\b(?:wiec|zatem|dlatego|i|lecz|ale|by|co)\b))'
_SWAN_COLOR = rf'\b(?:(?:jest|byl\w*)\s+{_COLOR}|{_NOT_WHITE}|{_PLUMAGE})\b{_COLOR_END}'
_ATTRIBUTE = re.compile(rf'\b{_COLOR}\s+{_SWAN}|{_SWAN}(?:,\s*ktor\w*|\s+takze)?\s+{_SWAN_COLOR}'
                        rf'|{_SWAN}\s+o\s+(?:kolorze\s+{_COLOR}|inn\w*\s+kolor\w*\s+niz\s+bial\w*)\b')
_MEMBERSHIP = re.compile(
    rf'\b(?:jest\s+{_SWAN}|nalezy\s+do\s+labedz\w*)\s*,?\s*(?:i|ale|lecz|jednak)\s+{_SWAN_COLOR}'
)
_IMPLICIT = re.compile(rf'^\s*(?:ten\s+ptak\s+)?{_SWAN_COLOR}')
_REFUTES = re.compile(r'\b(?:kontrprzyklad\w*|wyjatk\w*|obal\w*|falsyfik\w*|(?:za)?przecz\w*|'
                     r'wystarcz\w*|falsz\w*|upada\w*|nie\s+spelnia\s+(?:warunk\w*|regul\w*))\b')
_REJECT = re.compile(
    r'\b(?:nie\s+(?:jest\s+kontrprzyklad\w*|obal\w*|falsyfiku\w*|wystarcz\w*|zaprzecz\w*)'
    r'|czern\s+(?:jest|to)\s+(?:odcien\w*\s+)?biel\w*'
    r'|(?:nieprawda|nie jest prawda)\s*,?\s+ze[^.;!?]{0,80}\b(?:obal\w*|falsyfiku\w*|przecz\w*))\b'
)
_DENIES_MEMBERSHIP = re.compile(rf'\bnie\s+jest\s+{_SWAN}')
_AFFIRMS_WHITE = re.compile(rf'{_SWAN}\s+(?:(?:jednak|nadal)\s+)?jest\s+bial\w*\b')
_ALL_WHITE = re.compile(rf'\b(?:kazd\w*|wszystk\w*)\s+{_SWAN}\s+'
                        r'(?:(?:nadal|jednak|wciaz)\s+)?(?:sa|jest)\s+bial\w*')
_DENIED_QUANTIFIER = re.compile(r'\bnie\s*$')
_QUOTED_CLAIM = re.compile(
    r'\b(?:obal\w*|falsyfik\w*|przecz\w*|zaprzecz\w*)\s+(?:takie\s+)?'
    r'(?:twierdzeni\w*|zdani\w*|hipotez\w*|tez\w*)\s*(?:,?\s*(?:ze|jakoby))?\s*[:„"\s]*$'
)


def _falsify(text: str, _ref: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).casefold())
    initial = _INITIAL.match(body)
    if not initial or (initial[1] or initial[2]) != 'a' or any(
        (choice[1] or choice[2]) != 'a' for choice in _EXPLICIT.finditer(body)
    ):
        return 0.0, 'brak jednoznacznego poprawnego wyboru'

    reason = body[initial.end():].lstrip(' \t:—–-')
    if _ALTERNATIVE.match(reason):
        return 0.0, 'wskazano więcej niż jedną opcję'
    # An explicitly ruled-out distractor is not a second selection.
    distractors = list(_DISTRACTOR.finditer(reason))
    reason_parts = [reason[:distractors[0].start()] if distractors else reason]
    for i, choice in enumerate(distractors):
        end = distractors[i + 1].start() if i + 1 < len(distractors) else len(reason)
        discussion, *rest = re.split(r'[.;!?\n]', reason[choice.end():end], maxsplit=1)
        if not (_REJECT.search(discussion) or _DENIES_MEMBERSHIP.search(discussion)):
            return 0.0, 'wskazano więcej niż jedną opcję'
        if re.search(r'\b(?:ale|lecz|jednak)\s+(?:tez\s+)?(?:\w+\s+){0,3}obal\w*\b', discussion):
            return 0.0, 'sprzeczna ocena drugiej opcji'
        reason_parts.extend(rest)
    chosen_reason = '. '.join(reason_parts)

    explicit_negation = False
    for claim in _ALL_WHITE.finditer(chosen_reason):
        prefix = chosen_reason[:claim.start()]
        if _DENIED_QUANTIFIER.search(prefix):
            explicit_negation = True
        elif not _QUOTED_CLAIM.search(prefix):
            return 0.25, 'poprawna litera, lecz sprzeczne uzasadnienie'
    # Quantified claims were adjudicated above: do not mistake a quotation for an assertion.
    if (_REJECT.search(chosen_reason) or _DENIES_MEMBERSHIP.search(chosen_reason)
            or _AFFIRMS_WHITE.search(_ALL_WHITE.sub('', chosen_reason))):
        return 0.25, 'poprawna litera, lecz sprzeczne uzasadnienie'

    # Colour must describe the swan (or explicitly its plumage), not a nearby object.
    membership = _MEMBERSHIP.search(chosen_reason)
    if membership or ((_ATTRIBUTE.search(chosen_reason) or _IMPLICIT.search(chosen_reason)) and (
            _REFUTES.search(chosen_reason) or explicit_negation)):
        return 1.0, 'wskazano i uzasadniono kontrprzykład'
    return 0.25, 'poprawna litera, lecz brak uzasadnienia kontrprzykładu'

_T: list[Task] = [
    Task(key="log-falsyfikacja", domain="logika", level=2, lang="pl", tags=["edge"],
         title="Logika: co falsyfikuje twierdzenie",
         prompt=("Twierdzenie: „Każdy łabędź jest biały”. Który pojedynczy przykład je obala: "
                 "(a) czarny łabędź, (b) biała gęś, (c) niebieska sroka, (d) 1000 białych łabędzi? "
                 "Podaj literę i jedno zdanie uzasadnienia."),
         max_tokens=250,
         evaluator=_falsify,
         expect="(a) czarny łabędź — jeden kontrprzykład obala twierdzenie ogólne; reszta nic nie wnosi.")
]


def fill() -> None:
    register(_T)

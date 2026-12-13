# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-rejestr
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""pl-rejestr — Zmiana rejestru wypowiedzi

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_PANSTWO = re.compile(r'\bpanstw[aou]?\b|\bpanstwem\b')
# Slang i nieoficjalne formy 2. osoby liczby mnogiej, których forma „Państwo” nie dopuszcza.
_INFORMAL = re.compile(r'\b(?:ej|ogarn\w*|czemu|spoko|luz\w*|siema|hej|nara|wyslijcie|przeslijcie|zrobcie|'
                       r'sprawdzcie|dajcie|zalatwcie|napiszcie|odpiszcie|poprawcie|wyjasnijcie|ogarnijcie|'
                       r'mozecie|macie|wiecie|jestescie|zrobiliscie|wyslaliscie|przeslaliscie|wam|was|wasz\w*)\b')
_NOT_ARRIVED = re.compile(
    r'\b(?:nie\s+(?:\w+\s+){0,3}?(?:dotarl\w*|przyszl\w*|wplynel\w*|wplynel\w*|otrzymal\w*|dostal\w*|'
    r'(?:zostal\w*|byl\w*)\s+(?:\w+\s+)?(?:dostarczon\w*|przeslan\w*|doreczon\w*|wyslan\w*|wystawion\w*))|'
    r'brak\w*\s+(?:\w+\s+)?faktur\w*|nieotrzymani\w*|niedostarczeni\w*)')
_AGAIN = re.compile(r'\b(?:ponownie|znowu|znow|kolejny\s+raz|po\s+raz\s+kolejny|po\s+raz\s+drugi|'
                    r'nie\s+pierwszy\s+raz|kolejn\w+\s+(?:juz\s+)?(?:raz|miesiac\w*|okres\w*))\b')
_REQUEST = re.compile(r'\b(?:pros\w*|prosb\w*|wdzieczn\w*|uprzejmie|zwracam\s+sie|zwracamy\s+sie|liczymy|licze|'
                      r'oczekuj\w*)\b')
_URGENT = re.compile(r'\b(?:pilne\w*|pilnie|pilny\w*|szybk\w*|niezwloczn\w*|jak\s+najszybciej|jak\s+najpredzej|'
                     r'najszybsz\w*|najszybciej|w\s+trybie\s+pilnym|bezzwloczn\w*|priorytet\w*|w\s+najblizszym\s+czasie)\b')


def _eval_official(text: str, _ref: str = '') -> tuple[float, str]:
    """Po 1/3: forma „Państwo” bez slangu; faktura znów nie dotarła; prośba o szybkie załatwienie."""
    body = fold_diacritics(presentation_text(text)).casefold()
    if 'faktur' not in body:
        return 0.0, f'brak treści zadania (słowo o fakturze): {(text or "").strip()[:60]!r}'
    informal = sorted({m.group(0) for m in _INFORMAL.finditer(body)})
    register_ok = bool(_PANSTWO.search(body)) and not informal
    meaning = bool(_NOT_ARRIVED.search(body)) and bool(_AGAIN.search(body))
    request = any(_URGENT.search(body, m.start(), m.start() + 160) for m in _REQUEST.finditer(body))
    score = (register_ok + meaning + request) / 3
    return score, (f'forma Państwo bez slangu={register_ok}' + (f' (nieoficjalne: {", ".join(informal)})' if informal
                                                                 else '') +
                   f', faktura znów nie dotarła={meaning}, prośba o szybkie załatwienie={request}')


_T: list[Task] = [
    Task(
        key="pl-rejestr", domain="polski", level=3,
        title="Zmiana rejestru wypowiedzi",
        prompt=(
            "Przekształć zdanie na formę oficjalną (email do klienta, forma 'Państwo'), zachowując sens:\n"
            "`Ej, nie ogarniam czemu faktura znowu nie przyszła, ogarnijcie to szybko.`"
        ),
        max_tokens=300,
        evaluator=_eval_official,
        expect="Szanowni Państwo, uprzejmie proszę o pilne rozwiązanie sprawy faktury, która znowu nie dotarła. Z poważaniem",
    )
]


def fill() -> None:
    register(_T)

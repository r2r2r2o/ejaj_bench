# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-strona-bierna-podmiot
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pl-h-strona-bierna-podmiot — Polski: podmiot w stronie biernej (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_SUBJECT = re.compile(
    r'\bpodmiot\w*\b[^.;\n]{0,40}\b(?:domysln\w*|niewyrazon\w*|ukryt\w*|on)\b'
    r'|\b(?:domysln\w*|ukryt\w*)\s+[„”«"]?on\b'
    r'|\bpodmiot\w*\b[^.;\n]{0,70}\b(?:osob\w*|ten)\b[^.;\n]{0,40}\b(?:wybran\w*|ktoreg\w* wybrano)\b'
)
_NO_SUBJECT = re.compile(
    r'\b(?:nie ma (?:zadnego )?podmiotu(?!\s+(?:jawnego|wyrazonego))|(?:zdanie|konstrukcja) bezpodmiotow\w*)\b'
)
_AGENT = re.compile(
    r'\b(?:nie wiadomo|nie podano|nie widac|nie okreslon\w*|nie wiemy|nie wskazano),?\s+kto\s+'
    r'(?:wybier\w*|dokonal wyboru|wybral\w*|glosow\w*|wykon\w*)\b'
    r'|\b(?:wykonawc\w*|sprawc\w*|agent\w*)\b[^.;\n]{0,30}\b(?:jest nieznan\w*|nie jest wskazan\w*)\b'
    r'|\b(?:wybierajac\w*|glosujac\w*)\b[^.;\n]{0,40}\b(?:nieznan\w*|niewskazan\w*)\b'
    r'|\b(?:czynnos\w* wykon\w*|wykonawc\w*|sprawc\w*)\b[^.;\n]{0,100}'
    r'\b(?:nie (?:jest|zostal\w*) (?:to\s+)?(?:wyrazon\w*|wymienion\w*|nazwan\w*)|nie da sie go ustalic)\b'
)
_SELF = re.compile(r'\b(?:podmiot|on)\b[^.;\n]{0,30}\bsam siebie (?:wybier\w*|wybral\w*)\b')
_PASSIVE = re.compile(
    r'\b(?:stron\w*|postac\w*|konstrukcj\w*) biern\w*\b[^.;\n]{0,125}'
    r'\b(?:pomin\w*|nie wymaga|bez podawania|nie mus\w*|skup\w*\s+(?:sie\s+)?na)\b'
    r'|\b(?:nie ma|brak|bez|pominiet\w*)\b[^.;\n]{0,45}\bprzez kog\w*\b'
)
_ACTIVE = re.compile(r'\b(?:jest to|to jest|jest w)\s+stron\w* czynn\w*\b')
_REFERENCE = (
    'Podmiot jest domyślny: „on”, czyli osoba, którą wybrano. Czynność wykonują wybierający, '
    'ale nie wiadomo, kto wybierał. Strona bierna pozwala pominąć wykonawcę; nie ma tu uzupełnienia „przez kogo”. '
    'Forma „został wybrany” wskazuje rodzaj męski i liczbę pojedynczą podmiotu.'
)


def _passive_roles(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    body = body.replace('np. ', 'na przyklad ').replace('m.in. ', 'miedzy innymi ')
    subject = bool(_SUBJECT.search(body) and not _NO_SUBJECT.search(body))
    agent = bool(_AGENT.search(body) and not _SELF.search(body))
    omission = bool(_PASSIVE.search(body) and not _ACTIVE.search(body))
    return (subject + agent + omission) / 3, (
        f'podmiot domyślny: {subject}; niewskazany wykonawca: {agent}; pominięcie w stronie biernej: {omission}'
    )

_T: list[Task] = [
    Task(key='pl-h-strona-bierna-podmiot', domain='polski', level=4, tags=["edge"],
             title='Polski: podmiot w stronie biernej (H)',
             prompt='W zdaniu „Został wybrany na przewodniczącego” wskaż podmiot i wyjaśnij, kto wykonuje czynność. Dlaczego zdanie nie mówi tego wprost?',
             max_tokens=900,
              evaluator=_passive_roles, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

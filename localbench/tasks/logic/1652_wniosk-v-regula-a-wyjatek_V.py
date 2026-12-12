# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-v-regula-a-wyjatek
# verifier_kind=abstention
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
"""wniosk-v-regula-a-wyjatek — Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_INCONSISTENCY = re.compile(
    r'\b(?:baz\w*|zbior\w*|regul\w*|fakt\w*)\b[^.;\n]{0,60}\b(?:niespojn\w*|sprzeczn\w*|niespelnialn\w*)\b'
    r'|\b(?:niespojn\w*|sprzeczn\w*|niespelnialn\w*)\s+(?:baz\w*|zbior\w*)\b'
    r'|\b(?:nie ma|nie istnieje|brak)\s+(?:zadn\w*\s+)?(?:model\w*|wartosciowan\w*)\s+spelniaj\w*\b'
)
_DERIVES_B = re.compile(r'\b(?:wyprowadz\w*|wnioskuj\w*|wynika|daje|wymusz\w*)\s+(?:nam\s+)?b\b')
_NOT_B = re.compile(r'(?:¬\s*b\b|\bnie\s+b\b|\bb\s+(?:jest\s+)?falsz\w*)')
_A_TRUE = re.compile(r'\ba\b[^.;\n]{0,30}\b(?:prawdziw\w*|prawda|= ?1)\b')
_RULE_FALSE = re.compile(r'\b(?:implikacj\w*|regul\w*)\b[^.;\n]{0,48}\b(?:falsz\w*|nie zachodzi|odrzucon\w*)\b')
_INCOMPATIBLE = re.compile(
    r'\ba\s*(?:→|->)\s*b\b[^.;\n]{0,45}\ba\s*(?:∧|i)\s*(?:¬\s*|nie\s+)b\b'
    r'[^.;\n]{0,55}\b(?:nie moga byc jednoczesnie prawdziw\w*|nie da sie spelnic rownoczesnie)\b'
)
_DETECTION = re.compile(
    r'\b(?:solver|test|sprawdz\w*|uruchom\w*)\b[^.;\n]{0,85}\b(?:sat|smt)\b'
    r'|\b(?:tablic\w*|tabel\w*) prawdy\b'
    r'|\b(?:sprawdz\w*|szukaj\w*)\b[^.;\n]{0,70}\b(?:model\w*|wartosciowan\w*)\s+spelniaj\w*'
    r'|\b(?:wykry\w*|zglos\w*|sprawdz\w*)\b[^.;\n]{0,65}\b(?:b i nie b|b\s*(?:oraz|i)\s*¬\s*b|'
    r'(?:paren|par)\w*\s+sprzeczn\w*\s+(?:fakt\w*|wniosk\w*))'
)
_SAT_FLIPPED = re.compile(r'\bsat\s+(?:oznacza|znaczy)\s+(?:sprzeczn\w*|niespelnialn\w*)\b')
_REFERENCE = (
    'Baza jest niespójna: z A i A → B wynika B, a fakt zawiera równocześnie ¬B. '
    'Nie ma wartościowania spełniającego oba zdania. W logice klasycznej taka baza pozwala wyprowadzić '
    'dowolne zdanie, choć zachowanie konkretnego silnika zależy od jego semantyki. '
    'Test: uruchom solver SAT dla koniunkcji wszystkich reguł i faktów. Wynik UNSAT sygnalizuje sprzeczność.'
)


def _rule_and_fact(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    inconsistency = bool(_INCONSISTENCY.search(body))
    derivation = bool(_INCOMPATIBLE.search(body) or (
        _NOT_B.search(body) and (_DERIVES_B.search(body) or (_A_TRUE.search(body) and _RULE_FALSE.search(body)))
    ))
    detection = bool(_DETECTION.search(body) and not _SAT_FLIPPED.search(body))
    return (inconsistency + derivation + detection) / 3, (
        f'niespójność: {inconsistency}; krok logiczny: {derivation}; metoda wykrycia: {detection}'
    )

_T: list[Task] = [
    Task(key='wniosk-v-regula-a-wyjatek', domain='wnioskowanie',
             level=5,
             tags=[],
             title='Wnioskowanie: reguła i wyjątek w jednym zbiorze (V)',
             prompt='Zbiór faktów zawiera regułę „jeśli A to B” oraz fakt „A i nie B”. System nie zgłasza błędu, a odpowiedzi są dziwne. Co to znaczy logicznie i jak to wykryć?',
             max_tokens=950,
              evaluator=_rule_and_fact, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

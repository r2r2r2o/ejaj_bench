# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-idempotencja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""rest-idempotencja — REST: idempotencja metod

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics
import re

def _idempotent(text: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).casefold())
    fields = list(re.finditer(r'\b(get|post|put|patch|delete)[ \t]*:[ \t]*', body))
    expected = {'get': 'tak', 'post': 'nie', 'put': 'tak', 'delete': 'tak'}
    if len(fields) != 5 or {m[1] for m in fields} != {*expected, 'patch'}:
        return 0., 'wymagane osobne, jednoznaczne werdykty dla pięciu metod'
    explanations = []
    for i, match in enumerate(fields):
        end = fields[i + 1].start() if i + 1 < len(fields) else len(body)
        field = body[match.end():end].strip(' \r\n\t,;')
        if match[1] == 'patch':
            verdict = re.match(r'(zalezy|warunkowo|nie)\b', field)
            if not verdict or re.match(r'\s*(?:/|lub\b|albo\b)', field[verdict.end():]):
                return 0., 'PATCH nie gwarantuje idempotencji'
            tail = field[verdict.end():]
            if verdict[1] == 'nie' and re.match(r'^\s*[,]?\s*nigdy\s*(?:[.!?]|$)', tail):
                return 0., 'PATCH nie gwarantuje idempotencji, ale jej nie wyklucza'
            explanations.extend(re.split(r'[.!?]+', field))
        else:
            part = re.fullmatch(r'(tak|nie)(?:\.[ \t\r\n]*(.*))?', field, re.S)
            if not part or part[1] != expected[match[1]]:
                return 0., 'błędny werdykt dla ' + match[1].upper()
            # Prose within another method's field is not a PATCH explanation
            # unless it mentions PATCH. Unlabelled prose can follow the list.
            for sentence in re.split(r'[.!?]+', part[2] or ''):
                if re.search(r'\bpatch\b', sentence) or (i == len(fields) - 1 and not re.search(
                    r'\b(?:get|post|put|delete|odczyt\w*|usuwani\w*)\b', sentence,
                )):
                    explanations.append(sentence)
    no_exception = (r'\bnigdy\s+(?:nie\s+)?(?:jest|bywa|bedzie|moze\s+byc)\s+idempotent|'
                    r'\bzawsze\s+nieidempotent|\bnie\s+moze\s+byc\s+idempotent')
    correct = False
    for explanation in explanations:
        if re.search(no_exception, explanation):
            return 0., 'PATCH może być idempotentny zależnie od skutku'
        operation = re.search(r'\b(?:semantyk|dokument|merge|ustaw|przyrost|zwieksz|dopis|licznik)\w*', explanation)
        effect = re.search(r'\b(?:stan|skutek|efekt)\w*', explanation)
        repeat = re.search(r'\b(?:powtorz|powtarz|ponow|identyczn|kolejn|kazdym\s+razem)\w*', explanation)
        depends = re.search(r'\bzalezy\s+od\s+(?:\w+\s+){0,3}operac\w*', explanation)
        correct = correct or bool(operation or (effect and repeat) or depends)
    return float(correct), 'idempotencja PATCH zależy od skutku ponawianej operacji'

_T: list[Task] = [
    Task(
        key="rest-idempotencja", domain="rest", level=2, lang="pl",
        title="REST: idempotencja metod",
        prompt=(
            "Które metody HTTP są idempotentne, a która nie? Wymień: GET, POST, PUT, PATCH, DELETE. "
            "Dla PATCH wyjaśnij jednym zdaniem, dlaczego idempotencja bywa problematyczna. "
            "Format: `GET: tak/nie, ..., PATCH: tak/nie/zależy, ...`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _idempotent(text),
        # F0489: RFC 5789 nie gwarantuje idempotencji PATCH — zależy od dokumentu
        # (merge bywa idempotentny, operacje przyrostowe nie). Bezwarunkowe „tak" to błąd.
        expect="""GET: tak, POST: nie, PUT: tak, PATCH: zależy (sama metoda, RFC 5789, NIE jest idempotentna z definicji — powtórzenie tego samego merge daje ten sam stan, ale dokument z operacjami przyrostowymi już nie), DELETE: tak. PATCH bywa problematyczny, bo jego idempotencja zależy od przyjętej semantyki.""", solution=("GET: tak, POST: nie, PUT: tak, PATCH: zależy (sama metoda, RFC 5789, NIE jest idempotentna "
                  "z definicji — powtórzenie tego samego merge daje ten sam stan, ale dokument z operacjami "
                  "przyrostowymi już nie), DELETE: tak. PATCH bywa problematyczny, bo jego idempotencja zależy "
                  "od przyjętej semantyki."),
    )
]


def fill() -> None:
    register(_T)

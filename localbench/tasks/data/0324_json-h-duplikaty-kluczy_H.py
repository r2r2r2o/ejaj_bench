# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-duplikaty-kluczy
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""json-h-duplikaty-kluczy — JSON: zduplikowany klucz w obiekcie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_W = r'(?:\w+\s+){0,3}'
_LAST = r'(?:ostatni\w*|druga|drugi\w*|pozniejsz\w*|last|later|second)'
_KEEP = r'(?:wygryw\w*|zostaj\w*|zostanie|zachow\w*|zatrzym\w*|nadpis\w*|bierze|zwraca\w*|wins?|keeps?|overrid\w*|' \
        r'overwrit\w*|takes?|returns?)'
_TYPICAL_LAST = re.compile(
    rf'\b{_LAST}\s+{_W}{_KEEP}\b|\b{_KEEP}\s+{_W}{_LAST}\b|\b{_LAST}\s+(?:\w+\s+){{0,2}}(?:wins|one\s+wins)')
# Błędne opisy typowego zachowania (bez zastrzeżenia, że dotyczą tylko niektórych parserów).
_TYPICAL_WRONG = re.compile(
    rf'\b(?:typow\w*|wiekszos\w*|zwykle|most|typical\w*|kazdy|zawsze)\b[^.;\n]{{0,40}}?(?:'
    rf'{_KEEP}\s+{_W}(?:pierwsz\w*|first)\b|\b(?:zglos\w*|rzuc\w*|odrzuc\w*|raises?|throws?|rejects?)\b{_W}'
    rf'(?:blad\w*|wyjat\w*|error|exception|dokument\w*)?)'
    rf'|\b(?:polacz\w*|lacz\w*|scal\w*|merg\w*|combin\w*)\b[^.;\n]{{0,30}}?\b(?:tablic\w*|list\w*|array)')
_SOME = re.compile(r'\b(?:niektor\w*|inne|inny\w*|czasem|moga|moze|some|other|others|may|might|zdarza)\b')
_UNRELIABLE = re.compile(
    r'\b(?:specyfikacj\w*|standard\w*|rfc(?:\s*8259|\s*7159)?|ecma\w*|spec)\b[^.;\n]{0,80}?(?:\bnie\s+(?:\w+\s+)?'
    r'(?:gwarantuj\w*|okresla\w*|definiuj\w*|wymaga\w*|rozstrzyga\w*|precyzuj\w*|mowi)|milczy|\bshould\b|'
    r'powinn\w*\s+(?:\w+\s+)?unikaln\w*|zaleca\w*|undefined|unspecified|leaves?|does\s+not\s+(?:define|specify))'
    r'|\bnie\s+(?:jest\s+)?(?:gwarantowan\w*|zdefiniowan\w*|okreslon\w*|ustandaryzowan\w*)'
    r'|\b(?:zachowani\w*|wynik\w*|behaviou?r)\b[^.;\n]{0,30}?\b(?:niezdefiniowan\w*|nieokreslon\w*|undefined|'
    r'unspecified)|\b(?:zalez\w*)\s+(?:\w+\s+)?od\s+(?:\w+\s+)?(?:implementacj\w*|parser\w*|bibliotek\w*|jezyk\w*)'
    r'|\bimplementation[- ](?:dependent|defined|specific)|\bdepends\s+on\s+(?:the\s+)?(?:implementation|parser|library)'
    r'|\b(?:rozn\w*|inn\w*|niektor\w*|other|some|different)\s+(?:\w+\s+)?(?:parser\w*|bibliotek\w*|implementacj\w*|'
    r'implementations?|libraries)\b[^.;\n]{0,80}?\b(?:pierwsz\w*|first|blad\w*|error|odrzuc\w*|reject\w*|'
    r'inaczej|roznie|rozne|differently)'
    r'|\binteroperacyjn\w*|\binteroperab\w*')
_FALSE_GUARANTEE = re.compile(
    r'\b(?:standard\w*|specyfikacj\w*|rfc|spec)\b[^.;\n]{0,40}?\b(?:gwarantuj\w*|wymaga\w*|guarantees?|requires?)\b'
    r'[^.;\n]{0,40}?\b(?:ostatni\w*|last)'
    r'|\b(?:kazdy|wszystkie|zawsze|always|every|all)\b[^.;\n]{0,30}?\b(?:ostatni\w*|last)\b'
    r'|\b(?:bezpieczn\w*|safe)\b[^.;\n]{0,15}$')
_NEGATED = re.compile(r'\b(?:nie|not|no|never|ani)\s+(?:\w+\s+){0,2}$')


def _asserted(pattern: re.Pattern[str], body: str) -> list[re.Match[str]]:
    return [m for m in pattern.finditer(body) if not _NEGATED.search(body[max(0, m.start() - 20):m.start()])]


def _sentence_of(body: str, m: re.Match[str]) -> str:
    start = max(body.rfind('.', 0, m.start()), body.rfind('\n', 0, m.start())) + 1
    end = min((i for i in (body.find('.', m.end()), body.find('\n', m.end())) if i >= 0), default=len(body))
    return body[start:end]


def _duplicate_keys(text: str, _ref: str = '') -> tuple[float, str]:
    """0,5: typowy parser zostawia jedną (zwykle ostatnią) wartość; 0,5: standard tego nie ustala."""
    body = fold_diacritics(presentation_text(text)).casefold()
    wrong = [m for m in _asserted(_TYPICAL_WRONG, body) if not _SOME.search(_sentence_of(body, m))]
    behaviour = 0.5 if _asserted(_TYPICAL_LAST, body) and not wrong else 0.0
    false_guarantee = [m for m in _asserted(_FALSE_GUARANTEE, body)
                       if not re.search(r'\bnie\s+(?:\w+\s+)?(?:gwarantuj|wymaga)', _sentence_of(body, m))]
    reason = 0.5 if _asserted(_UNRELIABLE, body) and not false_guarantee else 0.0
    notes = ['zachowanie: ' + ('ok' if behaviour else (f'błędne: {wrong[0].group(0)}' if wrong else 'brak „ostatnia wygrywa”')),
             'dlaczego nie polegać: ' + ('ok' if reason else
                                         (f'fałszywa gwarancja: {false_guarantee[0].group(0)}' if false_guarantee
                                          else 'brak'))]
    return behaviour + reason, ' | '.join(notes)

_T: list[Task] = [
    Task(key="json-h-duplikaty-kluczy", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON: zduplikowany klucz w obiekcie",
             prompt=(
                 "Dokument zawiera w jednym obiekcie dwa razy to samo pole, z różnymi wartościami. "
                 "Powiedz, jak zachowa się typowy parser i dlaczego nie wolno na tym polegać."
             ),
             max_tokens=500,
             evaluator=_duplicate_keys,
             solution=(
                 "Większość parserów (`json.loads` po stronie serwera, `JSON.parse` w przeglądarce) "
                 "zatrzyma tylko jedną wartość — zwykle wygrywa ostatni duplikat, wcześniejszy jest "
                 "cicho odrzucany. Kolejność nie jest gwarantowana przez standard, więc inne "
                 "biblioteki mogą zostawić pierwszy, a różne implementacje dają różne wyniki. To "
                 "zabójca interoperacyjności: duplikatów nie wolno produkować, a przy odbiorze "
                 "trzeba je wykrywać i odrzucać dokument."
             ),
             expect="""Wygrywa ostatni w większości parserów, ale standard tego nie gwarantuje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie jest gwarantowan, niezdefiniowan, specyfikacja milczy, różne implementacje, interoperacyjn, wykryw, odrzuc, nie wolno produkować, nie wolno produkowac, nie produkować, nie produkowac.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-rycerze
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""logika-rycerze — Rycerze i łotrzy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Karta 131 core-v1: ostatnie niehipotetyczne stwierdzenie o każdej osobie, bez alternatyw.
_TYPE = r'(?i:(?P<neg>nie\s+(?:jest\s+)?)?(?P<t>rycerz\w*|lotr\w*|klam\w*|klamc\w*|prawdomown\w*|mowi\w*\s+prawde))'
_HYPOTHESIS = re.compile(r'(?i)\b(?:zalozmy|zakladajac|przypusc\w*|gdyby|jesli|jezeli|gdy|wtedy|to\s+znaczy\s+ze\s+gdyby)\b')
_CONCLUSION = re.compile(r'(?i)\b(?:wiec|zatem|dlatego|czyli|stad|ostatecznie|odpowiedz|wniosek)\b')
_ALTERNATIVE = re.compile(r'(?i)\b(?:lub|albo|czy|or|ewentualnie|nie\s+wiadomo|nie\s+da\s+sie)\b')


def _claims(body: str, person: str) -> list[tuple[int, str | None]]:
    """(pozycja, 'rycerz'|'lotr'|None) dla „A: łotr”, „A jest łotrem”, „A kłamie”; None = nierozstrzygnięte."""
    pattern = re.compile(r'(?<![\w.])' + person + r'\b\s*(?:[:=–—-]\s*|(?i:jest\s+|to\s+|zawsze\s+)*)'
                         r'(?P<value>[^\n,;.]*)')
    found = []
    for match in pattern.finditer(body):
        sentence_start = max(body.rfind(mark, 0, match.start()) for mark in '.!?\n;')
        prefix = body[sentence_start + 1:match.start()]
        cues = list(_HYPOTHESIS.finditer(prefix))
        if cues and not _CONCLUSION.search(prefix, cues[-1].end()):
            continue  # założenie albo następnik warunku, nie wniosek
        value = match.group('value')
        kind = re.match(r'\s*' + _TYPE, value)
        if _ALTERNATIVE.search(value.split(person == 'A' and ' B' or ' A')[0]):
            found.append((match.start(), None))
        elif kind:
            liar = bool(re.match(r'(?i)lotr|klam', kind.group('t')))
            found.append((match.start(), 'lotr' if liar != bool(kind.group('neg')) else 'rycerz'))
    return found


def _eval_knights(text: str) -> tuple[float, str]:
    """A: łotr (0,5) i B: rycerz (0,5) z ostatniego stwierdzenia o każdej osobie."""
    body = fold_diacritics(presentation_text(text or ''))
    result = {}
    for person in ('A', 'B'):
        claims = _claims(body, person)
        result[person] = max(claims)[1] if claims else None
    a_liar, b_knight = result['A'] == 'lotr', result['B'] == 'rycerz'
    return 0.5 * a_liar + 0.5 * b_knight, f"A={result['A']}, B={result['B']}"


_T: list[Task] = [
    Task(
        key="logika-rycerze", domain="logika", level=2,
        title="Rycerze i łotrzy",
        prompt=(
            "Na wyspie każdy mieszkaniec albo zawsze mówi prawdę (rycerz), albo zawsze kłamie (łotr).\n"
            "Spotykasz A i B. A mówi: 'Oboje jesteśmy łotrami'. Kim jest A, a kim B?\n"
            "Format: `A: <rycerz/łotr>, B: <rycerz/łotr>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_knights(text),
        expect="A: łotr, B: rycerz",
    )
]


def fill() -> None:
    register(_T)

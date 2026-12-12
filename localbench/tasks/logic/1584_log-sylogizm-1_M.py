# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-sylogizm-1
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""log-sylogizm-1 — Logika: sylogizm z zasięgiem (poziom trudny)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_VERDICT = re.compile(
    r'(?:^|(?<=[.!?;\n]))\s*(?:(?:odpowiedz|wniosek|ostatecznie)\s*:\s*)?'
    r'(tak|nie)(?=\s*(?:$|[.!?:,;–—-]|\b(?:bo|gdyz|poniewaz|wynika)\b))'
)
_DISJOINT = re.compile(
    r'\b(?:moze|moga|nie musza|nie musi)\b[^.!?]{0,100}\b(?:rozlaczn\w*|nie przecinac sie|'
    r'nie miec (?:zadn\w* )?czesci wspolnej|zadn\w* wspoln\w* element\w*|'
    r'(?:byc|nalezec do) (?:wsrod |grupy )?latajacych ssakow)\b'
)
_MIDDLE = re.compile(
    r'\b(?:nierozdzielon\w* srodk\w*|srodk\w*[^.!?]{0,50}(?:nierozdzielon\w*|nie (?:jest|zostal) rozdzielon\w*))\b'
)
_NO_GUARANTEE = re.compile(
    r'\b(?:nie gwarantuj\w*|nie wiemy|nie mowia|nie wiadomo|nie wskazuj\w*)\b'
    r'[^.!?]{0,100}\b(?:kot\w*|lataj\w*)\b'
)
_COUNTEREXAMPLE = re.compile(
    r'\b(?:moga|moglyby|mogl\w*|np|na przyklad)\b[^!?]{0,65}'
    r'\b(?:wylacznie|tylko|jedynie|sam\w*)\s+(?:nietoperz\w*|innego gatunku|inne ssaki)\b'
    r'|\b(?:wylacznie|tylko|jedynie)\s+(?:nietoperz\w*|inne ssaki)\b[^.!?]{0,40}\b(?:moga|moglyby)\b'
)
_FALSE_ENTAILMENT = re.compile(
    r'\b(?:przesadza|dowodzi|wynika),?\s+ze\s+(?:zadn\w* kot\w*|kot\w*)'
    r'\s+(?:nie moze|nie moga|nie lata\w*|musi|musza)\b'
)


def _syllogism(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold().strip('"“”„ ')
    decisions = list(_VERDICT.finditer(body))
    if len({match[1] for match in decisions}) > 1:
        return 0.0, 'sprzeczne decyzje'
    decision = bool(decisions and decisions[0][1] == 'nie')
    reason = body[decisions[0].end():].lstrip(' \t\n.!?:,;–—-') if decisions else body
    sentences = [sentence for sentence in re.split(r'[.!?]+', reason.replace('np.', 'np')) if sentence.strip()]
    explains = bool(len(sentences) == 1 and not _FALSE_ENTAILMENT.search(reason) and (
        _MIDDLE.search(reason)
        or (_COUNTEREXAMPLE.search(reason) and re.search(r'\blataj\w*|\bssak\w*', reason))
        or ('kot' in reason and 'lataj' in reason and (_DISJOINT.search(reason) or _NO_GUARANTEE.search(reason)))
    ))
    return (decision + explains) / 2, f'odpowiedź NIE: {decision}; jednozdaniowe uzasadnienie: {explains}'

_T: list[Task] = [
    Task(key="log-sylogizm-1", domain="logika", level=3,
             title="Logika: sylogizm z zasięgiem (poziom trudny)",
             prompt=("Wszystkie koty są ssakami. Niektóre ssaki latają. "
                     "Czy wynika z tego, że niektóre koty latają? Odpowiedz TAK/NIE "
                     "i uzasadnij jednym zdaniem, wskazując błąd rozumowania, jeśli istnieje."),
             max_tokens=400,
              evaluator=_syllogism,
              expect='NIE — zbiór kotów może być rozłączny ze zbiorem latających ssaków.')
]


def fill() -> None:
    register(_T)

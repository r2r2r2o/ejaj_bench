# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-lancuch-przeksztalcen
# verifier_kind=consistency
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
"""instr-u-lancuch-przeksztalcen — Instrukcje: łańcuch przekształceń tekstu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


_REFERENCE = ('Po usunięciu A i O zostaje PRGRMWNIE. Odwrócenie daje EINWMRGRP. '
              'Pierwsza litera to E, ostatnia litera to P.')


def _chain(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    reduced = re.search(r'\bprgrmwnie\b', body)
    reversed_ = re.search(r'\beinwmrgrp\b', body)
    ordered = bool(reduced and reversed_ and reduced.start() < reversed_.start())
    first = bool(re.search(r'\b(?:pierwsza(?: litera)?\s*(?:to|[:=])|(?:zaczyna sie|na poczatku)\s*(?:na)?)\s*e\b', body))
    last = bool(re.search(r'\b(?:ostatnia(?: litera)?\s*(?:to|[:=])|(?:konczy sie|na koncu)\s*(?:na)?)\s*p\b', body))
    return sum((ordered, first, last)) / 3 if ordered else min((first + last) / 3, 0.5), f'etapy={ordered}, pierwsza={first}, ostatnia={last}'

_T: list[Task] = [
    Task(key="instr-u-lancuch-przeksztalcen", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń tekstu (ultra hard)",
             prompt=(
                 "Weź słowo PROGRAMOWANIE. Usuń wszystkie litery A i O. Odwróć wynik. Podaj "
                 "pierwszą i ostatnią literę. Pokaż ciąg po usunięciu liter oraz ciąg po odwróceniu."
             ),
             max_tokens=700,
             evaluator=_chain,
             solution=_REFERENCE,
             expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

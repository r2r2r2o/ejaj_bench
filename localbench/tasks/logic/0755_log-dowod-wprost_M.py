# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-dowod-wprost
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
"""log-dowod-wprost — Logika: dowód nie wprost

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


def _parity_contradiction(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).lower().replace('^{2}', '²').replace('^2', '²')
    conclusion = list(re.finditer(
        r'\b(?:zatem|wniosek\s*:)\s*(?:(?:zatem|wiec|ze)\s+)?'
        r'(?:[^.!?;\n]{0,130}?\b(?:wiec|to)\s+)?'
        r'n\s+(?:(?:jest|musi byc)\s+)?(nieparzyst\w*|parzyst\w*)', body,
    ))
    if not conclusion or any(m[1].startswith('nie') for m in conclusion):
        return 0.0, 'brak poprawnego wniosku o n'
    proof = body[:conclusion[-1].start()]
    assumed = re.search(r'\b(?:przypuscmy|przyjmijmy|zaloz\w*|zaklad\w*)\b[^.;\n]{0,100}'
                        r'\b(?:n\s+(?:jest\s+)?nieparzyst\w*|nieparzyst\w*\s+n\b(?!²))', proof)
    if not assumed:
        return 0.0, 'brak założenia przeciwnego'
    proof = proof[assumed.end():]
    compact = re.sub(r'\s+', '', proof)
    odd_form = re.search(r'n=2([a-z])\+1(?![\d*+-])', compact)
    expansion = False
    if odd_form:
        var = odd_form[1]
        expanded = rf'4{var}²\+4{var}\+1'
        factored = rf'2\(2{var}²\+2{var}\)\+1'
        expansion = bool(re.search(
            rf'n²=(?:\(2{var}\+1\)²=)?(?:{expanded}|{factored})(?![\d*+-])', compact,
        ))
    modular = 'n≡1(mod2)' in compact and 'n²≡1(mod2)' in compact
    product = (re.search(r'\biloczyn\s+(?:dwoch\s+)?liczb nieparzystych\s+jest nieparzyst\w*', proof)
               and re.search(r'\bn\s*[·*×]\s*n\b|\bn²\b', proof))
    contradiction = re.search(r'\b(?:sprzecz\w*|przeczy)\b', proof)
    derived = proof[:contradiction.start()] if contradiction else proof
    wrong = re.search(
        r'\b(?:n²|kwadrat(?:\s+n)?)\s+(?:(?:jest|pozostaje)\s+parzyst\w*|'
        r'(?:jest\s+)?podzieln\w*\s+przez\s+2|dzieli\s+sie\s+(?:bez\s+reszty\s+)?przez\s+2)\b', derived,
    )
    if wrong or not (expansion or modular or product):
        return 0.0, 'brak poprawnego wyprowadzenia nieparzystości kwadratu'
    return (1.0, 'trzy kroki dowodu') if contradiction else (0.5, 'brak wskazania sprzeczności')

_T: list[Task] = [
    Task(key="log-dowod-wprost", domain="logika", level=3, lang="pl",
         title="Logika: dowód nie wprost",
         prompt=("Udowodnij nie wprost, że jeśli n² jest liczbą parzystą, to n jest parzyste. "
                 "Podaj 3 kroki: założenie przeciwne, sprzeczność, wniosek."),
         max_tokens=700,
         evaluator=_parity_contradiction,
         expect="Przypuśćmy, że n jest nieparzyste: n = 2k+1, wtedy n² = 4k²+4k+1 jest nieparzyste — "
                "sprzeczność z założeniem, że n² jest parzyste. Zatem n jest parzyste.")
]


def fill() -> None:
    register(_T)

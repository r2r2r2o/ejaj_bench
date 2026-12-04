# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-h-moneta-pamieta-historie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-h-moneta-pamieta-historie — Probabilistyka: pięć orłów — czy teraz reszka? (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_REFERENCE = ('Rzuty rzetelną monetą są niezależne, więc pięć orłów nie zmienia szansy reszki '
              'w następnym rzucie: nadal wynosi 1/2. Przekonanie, że seria musi się teraz wyrównać, '
              'to błąd gracza, zwany też błędem hazardzisty.')


def _independent_toss(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics((text or '').casefold())
    independence = re.search(r'\bniezalezn\w*|nie\s+(?:ma\s+pamieci|wplywa|zmienia|zalezy)', body)
    half = re.search(r'\breszk\w*[^.!?;\n]{0,90}(?:1\s*/\s*2\b|0[,.]5\b|\b50\s*%|jednej\s+drugiej|'
                     r'polow\w*|tyle\s+samo|nie\s+zmienia)', body)
    fallacy = re.search(r'\bblad\s+(?:gracza|hazardzisty)|\bgambler[’\']s\s+fallacy', body)
    higher = re.search(r'\breszk\w*\s+(?:jest\s+(?:juz\s+)?bardziej\s+prawdopodobna|'
                       r'(?:teraz\s+)?(?:wzrasta|rosnie)\b)', body)
    return float(bool(independence and half and fallacy and not higher)), 'wymagane: niezależność, niezmienna szansa i błąd gracza'

_T: list[Task] = [
    Task(key="prob-h-moneta-pamieta-historie", domain="probabilistyka", level=4,
             tags=["edge"],
             title="Probabilistyka: pięć orłów — czy teraz reszka? (H)",
             prompt=(
                 "Rzetelna moneta wypadła pięć razy jako orzeł. Kolega mówi: „teraz reszka jest "
                 "bardziej prawdopodobna”. Wyjaśnij, co jest nie tak w tym rozumowaniu i jaki "
                 "błąd statystyczny się za nim kryje."
             ),
             max_tokens=700,
             evaluator=_independent_toss, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)

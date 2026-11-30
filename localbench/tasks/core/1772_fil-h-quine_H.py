# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-h-quine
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
"""fil-h-quine — Metafizyka: nieodróżnialność (Quine)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _quine_rowniewaznosc(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    same = any(x in body for x in ('nie sa rozne empirycznie', 'empirycznie nieodroznialn', 'nieodroznialn empirycznie', 'empirycznie rownowazn', 'empirycznie nierozroznialn'))
    name = any(x in body for x in ('quine', 'holizm', 'niedookreslen'))
    return (1.0, 'równoważność i nazwa') if same and name else (0.0, 'wymagana równoważność empiryczna i nazwa podejścia')

_T: list[Task] = [
    Task(key="fil-h-quine", domain="filozofia", level=4, tags=["edge"],
             title="Metafizyka: nieodróżnialność (Quine)",
             prompt=(
                 "Dwie hipotezy: (A) „świat istnieje, a w nim jabłka”, (B) „świat istnieje, "
                 "a w nim jabłka i dodatkowo nieobserwowalne dusze jabłek”. Skoro żadnych "
                 "dusz nie da się zaobserwować i nie wywołują obserwowalnych skutków, "
                 "czy hipotezy są różne empirycznie? Nazwij pokrewne podejście Quine’a."
             ),
             max_tokens=500,
             evaluator=_quine_rowniewaznosc,
             solution="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów rozstrzygających poza całością doświadczenia (holizm potwierdzania), więc wybieramy prostszą.",
             expect="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów "
                    "decydujących o wyborze teorii poza całością doświadczenia (holizm "
                    "potwierdzania) — ale można wybrać prostszą (brzytwa).")
]


def fill() -> None:
    register(_T)

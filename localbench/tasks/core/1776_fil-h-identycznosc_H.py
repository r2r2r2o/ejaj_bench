# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-h-identycznosc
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
"""fil-h-identycznosc — Metafizyka: statek Tezeusza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _statek_kryterium(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    clauses = re.split(r'[.;\n]', body)
    for clause in clauses:
        if re.search(r'(ciaglosc|ciaglosci|historyczn)', clause) and re.search(r'\b(pierwsz\w*|oryginaln\w* statek|wymienian\w* statek)\b', clause):
            if not re.search(r'(?:nie|nie jest)\s+(?:ten sam\s+)?pierwsz', clause):
                return 1.0, 'pierwszy statek według ciągłości'
        if re.search(r'(material|oryginaln\w* desk)', clause) and re.search(r'\b(drug\w*|odbudowan\w*|zlozon\w*)\b', clause):
            return 1.0, 'drugi statek według materiału'
    return 0.0, 'brak powiązania kryterium z uzasadnionym wyborem statku'

_T: list[Task] = [
    Task(key="fil-h-identycznosc", domain="filozofia", level=4, tags=["edge"],
             title="Metafizyka: statek Tezeusza",
             prompt=(
                 "Statek Tezeusza: wymieniamy po kolei wszystkie deski. Potem z "
                 "oryginalnych desek składamy drugi statek. Który jest „tym samym” "
                 "statkiem? Odpowiedz, wskazując KRYTERIUM identyczności, którego używasz "
                 "(ciągłość / materiał / funkcja)."
             ),
             max_tokens=500,
             evaluator=_statek_kryterium,
             solution='Ciągłość historyczna wskazuje pierwszy statek, bo zachowuje nieprzerwaną linię wymian. Tożsamość materiału wskazuje drugi, złożony ze starych desek. Kryterium funkcjonalne wymaga dodatkowych informacji o funkcji obu statków; samo przyjęcie kryterium nie zawsze rozstrzyga wybór.',
             expect="Nie ma jednej odpowiedzi — zależy od przyjętego kryterium: ciągłość "
                    "historyczna wskazuje pierwszy, tożsamość materiału — drugi. "
                    "Dobra odpowiedź wskazuje konwencję, nie rozstrzyga arbitralnie.")
]


def fill() -> None:
    register(_T)

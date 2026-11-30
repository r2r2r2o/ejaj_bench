# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-v-paradoks-klamcy-formalnie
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""fil-v-paradoks-klamcy-formalnie — Logika: formalizacja paradoksu kłamcy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _paradoks_klamcy(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    contradiction = 'sprzecznos' in body
    derivation = ('odwrotnie' in body and 'prawdziw' in body and 'falsz' in body) or bool(re.search(r'l\s*[=↔]\s*¬\s*l', body))
    repair = any(x in body for x in ('metajezyk', 'tarsk', 'semantyczn\u0061 domknietosc', 'wielowartosciow', 'odrzucamy dwuwartosciow', 'odrzucic dwuwartosciow', 'odrzucic samoodniesien'))
    score = sum((contradiction, derivation, repair)) / 3
    return round(score, 2), 'sprzeczność, wyprowadzenie i jedna z metod ograniczenia paradoksu'

_T: list[Task] = [
    Task(key="fil-v-paradoks-klamcy-formalnie", domain="filozofia", level=5,
             title="Logika: formalizacja paradoksu kłamcy",
             prompt=(
                 "Zdanie L: „L jest fałszywe”. Załóż klasyczny rachunek zdań, w którym "
                 "każde zdanie ma dokładnie jedną z dwóch wartości. Wyprowadź sprzeczność "
                 "i powiedz, jakie założenie trzeba odrzucić, by jej uniknąć."
             ),
             max_tokens=600,
             evaluator=_paradoks_klamcy,
             solution='L = ¬L daje sprzeczność: prawdziwość L pociąga fałszywość i odwrotnie. Można odrzucić dwuwartościowość i badać odpowiednią logikę WIELOWARTOŚCIOWĄ; inna droga to podejście Tarskiego, ograniczające semantyczną domkniętość: predykat prawdy dla danego języka formułuje się w metajęzyku. Nie oznacza to zakazu wszelkiego samoodniesienia.',
             expect="L = ¬L → sprzeczność. Odrzucamy: dwuwartościowość (logiki wielowartościowe) "
                    "albo dopuszczalność samoodniesienia (Tarski: zakaz predykatu prawdy "
                    "w tym samym języku).")
]


def fill() -> None:
    register(_T)

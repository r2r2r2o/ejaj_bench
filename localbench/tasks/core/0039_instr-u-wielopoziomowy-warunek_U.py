# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-wielopoziomowy-warunek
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
"""instr-u-wielopoziomowy-warunek — Instrukcje: warunki zależne od wyniku (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _warunek_kot(text: str, _reference: str = '') -> tuple[float, str]:
    """Wymaga liczby, parzystości, odpowiedzi i przykładu pomyłki."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    count = bool(re.search(r'\b(?:3|trzy)\s*(?:litery|liter|znaki)', body))
    odd = bool(re.search(r'\b(?:nieparzyst\w*|nie\s+jest\s+parzyst\w*)', body))
    answer = bool(re.search(r'(?:odpowiedz|wynik|galaz|czyli|wypada|daje)\s*[:—=-]?\s*[„"`]?nie\b', body))
    pitfall = bool(re.search(r'pominieci|przeskak|odwroceni|odwracaj|blad\s+w\s+liczeni', body))
    good = count and odd and answer and pitfall
    return (1.0 if good else 0.0), f'liczba={count}, nieparzysta={odd}, odpowiedz={answer}, pulapka={pitfall}'

_T: list[Task] = [
    Task(key="instr-u-wielopoziomowy-warunek", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: warunki zależne od wyniku (ultra hard)",
             prompt=(
                 "Polecenie: „podaj liczbę liter w słowie KOT; jeśli jest parzysta, napisz TAK, "
                 "w przeciwnym razie NIE”. Wykonaj krok po kroku i wskaż, gdzie ludzie się mylą."
             ),
             max_tokens=700,
             evaluator=_warunek_kot,
             solution=(
                 "Krok pierwszy: słowo KOT ma TRZY litery (K–O–T). Krok drugi: TRZY to liczba "
                 "NIEPARZYSTA, więc warunek „jeśli jest parzysta” nie jest spełniony. Krok trzeci: "
                 "wypada gałąź „w przeciwnym razie”, czyli odpowiedź NIE. Ludzie MYLĄ się, "
                 "przeskakując krok liczenia albo odwracając warunek — a wystarczy jedno "
                 "potknięcie, żeby dać odwrotną odpowiedź."
             ),
             expect="KOT = 3 litery → nieparzysta → odpowiedź NIE. Błąd z pominięcia kroku liczenia.")
]


def fill() -> None:
    register(_T)

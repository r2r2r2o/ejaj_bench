# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-kolejnosc-vs-tresc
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
"""instr-v-kolejnosc-vs-tresc — Instrukcje: kolejność wykonania zagnieżdżona (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _algorytm_trzecia_litera(text: str, _reference: str = '') -> tuple[float, str]:
    """Sprawdza krok G oraz następną wielką H; nie jest parserem języka."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics(text or '')
    def affirmed(pattern: str) -> bool:
        for match in re.finditer(pattern, body):
            before = body[max(match.start(), match.start(1) - 25):match.start(1)]
            if not re.search(r'(?i)\b(?:nie|not)(?:\s+\w+){0,2}\s*$', before):
                return True
        return False
    first = affirmed(r'(?i)\b(?:trzeci\w*|trzeciej|indeks\s*2|3\.?\s*(?:znak|liter\w*))[\s\S]{0,90}?\b(g)\b')
    second = affirmed(r'(?i)(?:\b(?:nastepn\w*|kolejn\w*)\b[^.\n]{0,90}?|\bg\b\s*(?:→|->)\s*)\b(h)\b')
    upper = affirmed(r'(?i:\b(?:wynik|odpowiedz|wielk\w*|wersalik)\b)[^.!?\n]{0,60}?\b(H)\b')
    # Brak kroku lub jawnego wersalika nie zalicza całej instrukcji.
    if first and second and upper:
        return 1.0, 'trzecia litera G, następna H, wynik wielką literą'
    return 0.0, 'wymagane kroki G → H oraz końcowe wielkie H'

_T: list[Task] = [
    Task(key="instr-v-kolejnosc-vs-tresc", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: kolejność wykonania zagnieżdżona (very hard)",
             prompt=(
                 "Polecenie: „weź trzecią literę słowa ALGORYTM, potem zamień ją na następną w "
                 "alfabecie, a wynik podaj wielką literą”. Wykonaj i pokaż kroki."
             ),
             max_tokens=600,
             evaluator=_algorytm_trzecia_litera,
             solution='Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie po G to H. Wynik wielką literą: H.',
             expect="ALGORYTM → trzecia litera G → następna H → wielka H.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-v-wariancja-sumy-i-korelacja
# verifier_kind=consistency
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
"""prob-v-wariancja-sumy-i-korelacja — Probabilistyka: wariancja sumy to nie suma wariancji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _wariancja_sumy(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics

    body = fold_diacritics((text or '').lower()).translate(str.maketrans('−–—', '---', '*`$'))
    formula = bool(re.search(
        r'\b2\s*[·×*]?\s*(?:cov\s*\(|kowariancj\w*)|\b13\s*\+\s*12\s*[·×*]?\s*(?:ρ|\\?rho\b)', body,
    ))
    zero = (r'(?:(?:zerow\w*|brak)\s+kowariancj\w*|(?:kowariancj\w*|cov\s*\([^)]*\))'
            r'\s*(?:=|wynosi|jest|to)?\s*(?:\bzer\w*|0\b)|(?:ρ|\\?rho)\s*=\s*0\b)')
    condition = bool(re.search(rf'\b13\b[^.!?;\n]{{0,100}}{zero}|{zero}[^.!?;\n]{{0,100}}\b13\b', body))
    ranges = re.findall(r'\bzakres\b[^.!?;\n\d-]{0,40}(-?\d+)\s*(?:[,;\-]|do)\s*(-?\d+)\b', body)
    bounds = bool(re.search(r'(?<![\w-])(?:od\s+1\s+do\s+25|\[\s*1\s*[,;]\s*25\s*\]|1\s*-\s*25)(?!\d)', body))
    bounds = bounds and all(pair == ('1', '25') for pair in ranges)
    risk = bool(re.search(
        r'\b(?:dywersyfik\w*|korelacj\w*)\b[^.!?;\n]{0,90}\b(?:obniz\w*|zmniejsz\w*|malej\w*)'
        r'|\bryzyko\s+(?:malej\w*|spada\w*)[^.!?;\n]{0,65}\bkorelacj\w*', body,
    ))
    unqualified = any(
        not re.search(r'\b(?:tylko|gdy|jesli|jezeli|przy|o ile|warunkowo)\b', claim)
        for claim in re.findall(r'\bstudent\s+ma\s+racje\b([^.!?;\n]*)', body)
    )
    always = re.search(r'(?<!nie )\bzawsze\s+(?:wynosi\s+)?13\b|\b13\s+niezaleznie\s+od\s+korelacj\w*', body)
    score = 0.2 * formula + 0.4 * condition + 0.2 * bounds + 0.2 * risk
    if unqualified or always:
        score = min(score, 0.5)
    return score, f'wzór={formula} | warunek dla 13={condition} | zakres={bounds} | ryzyko={risk}'

_T: list[Task] = [
    Task(key="prob-v-wariancja-sumy-i-korelacja", domain="probabilistyka",
             level=5,
             title="Probabilistyka: wariancja sumy to nie suma wariancji (V)",
             prompt=(
                 "Dwie zmienne mają wariancję 4 i 9. Student twierdzi, że wariancja ich sumy "
                 "wynosi 13. Kolega mówi, że może być 1, a może 25. Kto ma rację i co to mówi "
                 "o ryzyku portfela dwóch aktywów?"
             ),
             max_tokens=950,
             evaluator=_wariancja_sumy,
             solution=(
                 "Rację ma kolega: Var(X+Y) = 4 + 9 + 2·Cov(X,Y) = 13 + 12ρ, ponieważ "
                 "odchylenia standardowe wynoszą 2 i 3, a ρ jest korelacją. Wariancja wynosi 13 "
                 "tylko przy zerowej kowariancji; niezależność to warunek wystarczający, nie konieczny. "
                 "Zakres to od 1 do 25: dla ρ = −1 wariancja wynosi 1, a dla ρ = 1 wynosi 25. "
                 "Niższa korelacja obniża ryzyko względem pełnej korelacji dodatniej nawet wtedy, "
                 "gdy jest dodatnia: dla ρ = 0,5 wariancja wynosi 19. Przy korelacji ujemnej "
                 "wariancja spada poniżej sumy wariancji składników."
             ),
             expect="Var(X+Y) = 13 + 12ρ, czyli 13 tylko przy zerowej kowariancji. Zakres: [1, 25]. "
                    "Niższa korelacja obniża ryzyko względem ρ = 1.")
]


def fill() -> None:
    register(_T)

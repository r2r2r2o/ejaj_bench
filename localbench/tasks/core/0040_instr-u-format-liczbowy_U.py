# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-format-liczbowy
# verifier_kind=rubric_judge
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
"""instr-u-format-liczbowy — Instrukcje: format liczbowy i zaokrąglanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_RESULT = re.compile(r'(?:^\s*|\bwynik(?:\s+to)?\s*:?\s*)(\d+[.,][ \t]*\d+)(?![\d.,]\d)', re.M)


def _rounded_result(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).lower()
    values = _RESULT.findall(body)
    if not values or any(value != '3,33' for value in values):
        return 0.0, 'wymagany wynik 3,33 z przecinkiem i bez spacji'
    rounding = re.search(r'\b(?:trzeci\w* (?:cyfr\w*|miejsc\w*)|po dwoch cyfrach\b[^.\n]{0,40}\bkolejna)\b', body)
    pitfall = re.search(r'\b(?:kropk\w*|separator\w*|przecin\w*|spacj\w*|jedno miejsce|dopis\w* zero)\b', body)
    wrong = re.search(
        r'\b(?<!nie )zaokragl\w* (?:wynik )?w gore\b'
        r'|\btrzeci\w* cyfra (?:to|jest) (?:[0124-9]|zero|jeden|dwa|cztery|piec|szesc|siedem|osiem|dziewiec)\b',
        body,
    )
    if rounding and pitfall and not wrong:
        return 1.0, 'wynik i wyjaśnienie zaokrąglenia oraz formatu'
    return 0.5, 'poprawny wynik bez omówienia zaokrąglenia i pułapek zapisu'

_T: list[Task] = [
    Task(key="instr-u-format-liczbowy", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: format liczbowy i zaokrąglanie (ultra hard)",
             prompt=(
                 "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, "
                 "z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki."
             ),
             max_tokens=700,
             evaluator=_rounded_result,
             solution=(
                 "10/3 to 3,3333… (ułamek dziesiętny okresowy); trzecie miejsce to 3, "
                 "więc po zaokrągleniu do dwóch miejsc wynik to 3,33. Separator to przecinek; "
                 "zapis jest bez spacji. Zapis 3,3 ma tylko jedno miejsce; trzeba wrócić "
                 "do obliczenia i zaokrąglić do 3,33, a nie dopisywać zero, gdyż 3,30 "
                 "jest inną wartością niż właściwy wynik."
             ),
             expect="""3,33 — przecinek, dwa miejsca, bez spacji; zaokrąglenie patrzy na trzecią cyfrę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: trzecie miejsce, trzecia cyfra, zaokraglenie w dol, zaokrąglenie w dół, okresow, nieskonczon, 0,3333, ulamek dziesietny.""")
]


def fill() -> None:
    register(_T)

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

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="instr-u-format-liczbowy", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: format liczbowy i zaokrąglanie (ultra hard)",
             prompt=(
                 "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, "
                 "z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki."
             ),
             max_tokens=700,
             evaluator=reject_specific_claim(must_have([
                 ['trzy i trzydziesci trzy setne', '3,33', 'trzydzieści trzy setne', 'trzydziesci trzy setne'],
                 ['trzecie miejsce', 'trzecia cyfra', 'zaokraglenie w dol', 'zaokrąglenie w dół'],
                 ['przecinek', 'konwencja polska', 'separator dziesietny'],
                 ['okresow', 'nieskonczon', '0,3333', 'ulamek dziesietny'],
                 ['bez spacji', 'spacja przy tysiacach', 'nie wstawiac spacji'],
             ]), [r'zapis 3,3 jest bledem.{0,15}trzeba dopisac zero']),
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

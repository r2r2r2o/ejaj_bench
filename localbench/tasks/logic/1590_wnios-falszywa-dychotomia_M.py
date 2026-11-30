# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wnios-falszywa-dychotomia
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""wnios-falszywa-dychotomia — Wnioskowanie: znajdź błąd w rozumowaniu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wnios-falszywa-dychotomia", domain="wnioskowanie", level=3,
             title="Wnioskowanie: znajdź błąd w rozumowaniu",
             prompt=("Ktoś argumentuje: „Albo kupujemy nowy serwer, albo projekt padnie. "
                     "Nie kupiliśmy nowego serwera. Więc projekt padnie.” "
                     "Czy wniosek wynika z tych przesłanek? Oceń też, czy pierwsza przesłanka "
                     "jest uzasadniona i jakie możliwości mogłaby pomijać."),
             max_tokens=400,
             evaluator=must_have([
                 [["falszyw", "fałszyw", "dychotomi", "alternatyw"]],
                 [["załozen", "założen", "przesłank", "przeslank"]],
                 [["inne", "trzecia opcja", "więcej niż dwie"]],
                 [["wynika logicznie", "logicznie wynika", "wynika z przesłanek", "sylogizm alternatywn", "poprawny schemat"]],
             ]),
             expect="""Z P lub Q i nie P logicznie wynika Q. Fałszywa dychotomia może dotyczyć nieuzasadnionej pierwszej przesłanki, nie poprawności schematu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: inne, trzecia opcja, więcej niż dwie.""",
             solution="Wniosek logicznie wynika z przesłanek: P lub Q oraz nie P daje Q (sylogizm alternatywny). Jednak pierwsza przesłanka może być fałszywa: pomija inne opcje, np. optymalizację lub chmurę. To możliwa fałszywa dychotomia w przesłance, a nie błąd formy wnioskowania.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-wzorzec-sekwencji
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""anomalie-wzorzec-sekwencji — Wykrywanie wzorców: ukryta reguła sekwencji (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anomalie-wzorzec-sekwencji", domain="anomalie", level=5,
             title="Wykrywanie wzorców: ukryta reguła sekwencji (bardzo trudne)",
             prompt=("Dany jest ciąg: 2, 3, 5, 7, 11, 13, 17, 19, 23. Podaj następny wyraz. "
                     "A gdyby ciąg był: 2, 3, 5, 7, 11, 13, 17, 20, 23 — wskaż wyraz zaburzający "
                     "regułę i wyjaśnij, jaką własność liczby on łamie."),
             max_tokens=450,
             evaluator=must_have([
                 ["29"],
                 # „20" i „19" są w treści zadania — punkt musi wymagać UZASADNIENIA
                 # (20 nie jest pierwsze, dzieli się), nie przepisania liczby
                 ["nie pasuje 20", "20 nie pasuje", "20 jest nie na miejscu",
                  "wyraz zaburzajac", "wyraz zaburzający", "zaburza regule", "zaburza regułę"],
                 [["pierwsz", "liczb pierwsz", "prime"]],
                 [["nie jest pierwsz", "nie jest liczbą pierwsz", "zlozon", "złożon",
                   "przywrocic 19", "przywrócić 19"]],
             ]),
             expect="Pierwszy ciąg to liczby pierwsze, więc następna to 29. W drugim ciągu liczba 20 "
                    "jest nie na miejscu — nie jest pierwsza (dzieli się przez 2, 4, 5, 10). "
                    "Reguła „liczby pierwsze” jest złamana dokładnie w tym miejscu, a po niej "
                    "ciąg wraca do 23.",
             solution="Następna liczba to 29 (liczby pierwsze). W drugim ciągu nie pasuje 20 — "
                      "nie jest liczbą pierwszą (2×10, 4×5). Poprawna wartość na tej pozycji to 19, "
                      "a po niej 23. Reguła: kolejne liczby pierwsze.")
]


def fill() -> None:
    register(_T)

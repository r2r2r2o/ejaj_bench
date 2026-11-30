# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-h-rola-a-zakres
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""azure-h-rola-a-zakres — Azure: rola i zakres uprawnień (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-rola-a-zakres", domain="azure", level=4,
             tags=["statyczna", "edge"],
             title="Azure: rola i zakres uprawnień (H)",
             prompt=("Użytkownik ma rolę Contributor na grupie zasobów zawierającej VM. "
                     "Po dodaniu Reader na subskrypcji w portalu widzi mniej zasobów. "
                     "Czy samo dodanie roli mogło odebrać uprawnienia? Wyjaśnij zakresy "
                     "i podaj możliwe kroki diagnostyczne."),
             max_tokens=900,
             evaluator=must_have([
                 ["dziedzicz", "w dół", "w dol"],
                 ["addytywn", "sumują", "sumuja", "nie odbiera", "nie odebra", "nie zmniejsz"],
                 ["odczyt", "read", "arm"],
                 ["deny", "filtr", "tenant", "tożsamość", "tozsamosc", "check access"],
             ]),
             solution=("Role są addytywne: dodanie Reader nie odbiera uprawnień Contributor. "
                       "Przypisania dziedziczą się w dół; Contributor na grupie daje odczyt ARM "
                       "zasobów tej grupy, w tym VM. Nie jest wymagany odczyt każdego przodka. "
                       "Sprawdź tożsamość i tenant, filtry portalu, zmiany przypisań oraz deny assignment."),
             expect="Role sumują się i dziedziczą w dół; Contributor obejmuje odczyt VM. "
                    "Sprawdź tożsamość, filtr, zmiany przypisań i deny assignment.")
]


def fill() -> None:
    register(_T)

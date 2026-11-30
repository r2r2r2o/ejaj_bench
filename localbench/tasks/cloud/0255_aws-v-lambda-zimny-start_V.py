# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-v-lambda-zimny-start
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
"""aws-v-lambda-zimny-start — AWS: Lambda wolna tylko czasem (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-v-lambda-zimny-start", domain="aws", level=5, tags=["statyczna"],
             title="AWS: Lambda wolna tylko czasem (very hard)",
             prompt=(
                 "Funkcja Lambda działa szybko w testach, ale użytkownicy skarżą się na 3-sekundowe "
                 "opóźnienia. Co odpowiada za te skoki i jak je ograniczyć?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["zimny start", "zimnego startu", "cold start"],
                 ["inicjalizacj", "inicjalizacji", "konstruktor", "import", "laduje", "ładowanie"],
                 ["provisioned concurrency", "provisioned", "rezerwowa współbieżność", "warm", "podgrzew"],
                 ["vpc", "eni", "sieci", "podsiec", "podsiec"],
                 ["pamięć", "pamiec", "cpu", "dłuższy", "dluższy", "więcej mocy"],
             ]),
             solution=(
                 "To ZIMNY START: nowa instancja środowiska musi zainicjalizować runtime, więc "
                 "koszt to import modułów, tworzenie klientów i — jeśli funkcja jest w VPC — "
                 "podłączenie ENI. Skoki pojawiają się przy skalowaniu i po bezczynności, nie w "
                 "teście. Łagodzenie: provisioned concurrency (utrzymuje podgrzane środowiska), "
                 "inicjalizacja poza handlerem, więcej pamięci (proporcjonalnie więcej CPU) i "
                 "unikanie VPC, gdy nie jest potrzebne."
             ),
             expect="""Zimny start (init + ENI w VPC); leczy provisioned concurrency i init poza handlerem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: inicjalizacj, inicjalizacji, konstruktor, import, laduje, ładowanie, pamięć, pamiec, cpu, dłuższy, dluższy, więcej mocy.""")
]


def fill() -> None:
    register(_T)

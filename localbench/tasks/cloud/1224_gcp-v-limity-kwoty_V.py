# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-v-limity-kwoty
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
"""gcp-v-limity-kwoty — GCP: skalowanie zatrzymało się na dwudziestej instancji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-limity-kwoty", domain="gcp", level=5,
             tags=["statyczna"],
             title="GCP: skalowanie zatrzymało się na dwudziestej instancji",
             prompt=(
                 "Automatyczne skalowanie stanęło na dwudziestu instancjach, choć obciążenie "
                 "rośnie dalej i konfiguracja pozwala na dwieście. Wyjaśnij, gdzie szukać "
                 "ograniczenia i jak je zdjąć bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kwot", "quota", "limit", "przydział", "przydzial", "przydziel"],
                 ["projekt", "konto", "organizacj", "per projekt", "region"],
                 ["prośb", "prosb", "wniosek", "zwiększen", "zwiekszen", "podniesien"],
                 ["strefa", "stref", "region", "zasób", "zasob", "cpu", "adres", "dysk", "ile"],
             ]),
             solution=(
                 "Jedną z możliwych przyczyn jest LIMIT platformy: "
                 "KWOTA (quota) jest PRZYDZIELONA PER PROJEKT, REGION i TYP ZASOBU — procesory, "
                 "adresy, dyski, a nawet liczba instancji. Widać ją w konsoli monitoringu kwot. "
                 "Zdjęcie: złożyć WNIOSEK o ZWIĘKSZENIE dla konkretnego zasobu w konkretnym "
                 "regionie i poczekać na akceptację. Inny REGION może mieć osobną pulę, "
                 "ale STREFY tego samego regionu współdzielą kwotę regionalną; zmiana strefy "
                 "może pomóc przy braku fizycznej pojemności. Warto sprawdzić, "
                 "czy nie wyczerpał się ADRES IP albo DYSK, bo one mają osobne limity, i "
                 "zostawić zapas na skalowanie w górę w godzinach szczytu."
             ),
             expect="Kwota per projekt/region/zasób; wniosek o zwiększenie, ewentualnie inny region; zapas.")
]


def fill() -> None:
    register(_T)

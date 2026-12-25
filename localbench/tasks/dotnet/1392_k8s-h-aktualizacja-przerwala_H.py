# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-h-aktualizacja-przerwala
# verifier_kind=consistency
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
"""k8s-h-aktualizacja-przerwala — Kubernetes: wdrożenie nowej wersji zatrzymało się w połowie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-h-aktualizacja-przerwala", domain="kubernetes", level=4,
             tags=["edge", "statyczna"],
             title="Kubernetes: wdrożenie nowej wersji zatrzymało się w połowie",
             prompt=(
                 "Aktualizacja Deploymentu w Kubernetesie zatrzymała się: część Podów działa w starej "
                 "wersji, część w nowej, a kolejne próby nie ruszają. Wyjaśnij, dlaczego aktualizacja stoi, i "
                 "jak bezpiecznie wrócić do działającej wersji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["gotow", "gotowosc", "ready", "probe", "sond", "nie przechodz", "nie wstaje"],
                 ["strategi", "rolling", "krocząc", "kroczac", "maksymaln", "partia", "fala"],
                 ["wycofan", "rollback", "poprzedni", "wstecz", "rewizj", "historia"],
                 ["przyczyn", "opis", "log", "zdarzen", "nie usuwaj", "zachowaj", "diagnoz"],
             ]),
             solution=("RollingUpdate czeka na gotowość nowych Podów; błędna sonda lub problem "
                       "uruchomienia może zatrzymać aktualizację. Zbierz opis, zdarzenia i logi, "
                       "sprawdź historię i wycofaj do poprzedniej rewizji. Przy jednej replice "
                       "maxUnavailable: 0 i maxSurge: 1 mogą utrzymać stary zdrowy Pod, aż nowy "
                       "będzie gotowy, jeśli są zasoby i aplikacja na to pozwala. To nie gwarantuje "
                       "dostępności, gdy jedyny stary Pod już nie działa."),
             expect="Sprawdzić gotowość, przyczynę i historię, wykonać rollback; strategia surge i stan starego Poda warunkują dostępność.")
]


def fill() -> None:
    register(_T)

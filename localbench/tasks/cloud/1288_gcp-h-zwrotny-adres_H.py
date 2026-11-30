# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-h-zwrotny-adres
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
"""gcp-h-zwrotny-adres — GCP: zwrotny adres IP a mit „stałego IP” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='gcp-h-zwrotny-adres', domain='gcp', level=4, tags=["edge", "statyczna"],
             title='GCP: zwrotny adres IP a mit „stałego IP” (H)',
             prompt='Maszyna w GCP ma „zewnętrzny” adres IP, ale po restarcie się zmienił, choć nie zmieniano konfiguracji. Jaki typ adresu był przypisany i co zrobić, by się nie zmieniał?',
             max_tokens=900,
             evaluator=must_have([
                 ['efemeryczn', 'ephemeral', 'tymczasow'],
                 ['statyczn', 'static', 'zarezerwowan'],
                 ['restart', 'zatrzyman', 'uruchomien'],
                 ['rezerwacj', 'reserve', 'adres statyczny'],
             ]),
             solution='Adres był EFEMERYCZNY (ephemeral): GCP przydziela go na czas życia instancji, a przy zatrzymaniu i ponownym uruchomieniu maszyna dostaje NOWY adres z puli. Adres STATYCZNY trzeba ZAREZERWOWAĆ jawnie („gcloud compute addresses create”) i przypisać do zasobu — wtedy pozostaje ten sam także po restarcie. Uwaga: rezerwacja ma koszt, gdy adres nie jest przypisany do działającej maszyny, więc rezerwowanie „na zapas” to strata pieniędzy. Dodatkowo: adres wewnętrzny jest trwały tylko wtedy, gdy nie jest efemeryczny — domyślnie wewnętrzny adres też bywa przydzielany na nowo przy odtworzeniu instancji. W praktyce dla usług publicznych lepiej używać adresu statycznego z load balancerem, a maszyny trzymać za nim. To samo dotyczy DNS: rekord powinien wskazywać na nazwę, nie na surowy adres.',
             expect='To adres efemeryczny — zmienia się przy ponownym uruchomieniu. Zarezerwuj adres statyczny (compute addresses create) i przypisz go do zasobu.')
]


def fill() -> None:
    register(_T)

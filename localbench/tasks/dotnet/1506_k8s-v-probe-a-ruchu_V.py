# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-v-probe-a-ruchu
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""k8s-v-probe-a-ruchu — Kubernetes: gotowość a ruch do poda (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='k8s-v-probe-a-ruchu', domain='kubernetes',
             level=5,
             tags=['statyczna'],
             title='Kubernetes: gotowość a ruch do poda (V)',
             prompt='Nowy pod wstaje, ale nie dostaje ruchu, choć proces nasłuchuje. Kontrola żywotności przechodzi. Co decyduje o wysłaniu ruchu i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['gotowo', 'gotowos', 'readiness'],
                 ['liveness', 'żywotnoś', 'zywotnos'],
                 ['endpoint', 'usług', 'uslug', 'serwis'],
                 ['service', 'selektor', 'label', 'etykiet', 'port'],
             ]),
             solution='O wysyłaniu ruchu decyduje GOTOWOŚĆ (readiness), a nie żywotność (liveness): dopóki pod nie jest gotowy, nie trafia do ENDPOINTÓW USŁUGI, nawet jeśli proces działa i odpowiada na kontrolę żywotności. Sprawdzenie: stan gotowości poda, jego wpis w endpointach USŁUGI, poprawność SELEKTORA i ETYKIET oraz zgodność PORTU w usłudze z portem kontenera. Częste przyczyny: kontrola gotowości sprawdza złą ścieżkę (dostaje 404) albo za krótki czas oczekiwania przy wolnym starcie. Naprawa: poprawna ścieżka i progi, a przy długim starcie osobna kontrola startowa. Zasada: liveness mówi „restartuj”, readiness „wysyłaj ruch” — mylenie ich kończy się restartami działającej aplikacji.',
             expect="""O wysyłaniu ruchu decyduje GOTOWOŚĆ (readiness), a nie żywotność (liveness): dopóki pod nie jest gotowy, nie trafia do ENDPOINTÓW USŁUGI, nawet jeśli proces działa i odpowiada na kontrolę żywotności.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: service, selektor, label, etykiet, port.""")
]


def fill() -> None:
    register(_T)

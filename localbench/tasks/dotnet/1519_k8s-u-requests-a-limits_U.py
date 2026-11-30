# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-u-requests-a-limits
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
"""k8s-u-requests-a-limits — Kubernetes: pod nie startuje mimo wolnych zasobów (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='k8s-u-requests-a-limits', domain='kubernetes',
             level=6,
             tags=['statyczna'],
             title='Kubernetes: pod nie startuje mimo wolnych zasobów (U)',
             prompt='W klastrze jest wolna pamięć, a pod pozostaje w stanie oczekiwania i nie jest uruchamiany. Co decyduje o przydziale i jak to poprawić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['requests', 'żądania', 'zadania'],
                 ['scheduler', 'harmonogram', 'planowanie'],
                 ['limit', 'przydział', 'przydzial'],
                 ['wolnych', 'wolne', 'rezerwacj', 'suma'],
             ]),
             solution='Scheduler patrzy na REQUESTS (żądania), a nie na bieżące zużycie: rezerwuje zadeklarowaną wartość na węźle, nawet jeśli aplikacja jej nie używa. Jeśli suma REQUESTS na wszystkich węzłach przekracza pojemność, pod nie zostanie uruchomiony — mimo WOLNEJ pamięci, bo jest zarezerwowana, a nie zajęta. Poprawka: urealnić wartości żądań (zmierzyć rzeczywiste zużycie), rozważyć automatyczne skalowanie i większą liczbę mniejszych węzłów. LIMITY to osobna sprawa: określają górną granicę, a nie rezerwację. Zasada: „nie ma miejsca” w Kubernetesie znaczy „nie ma nieprzydzielonej rezerwacji”, a nie „brak wolnej pamięci”.', expect="""Scheduler patrzy na REQUESTS (żądania), a nie na bieżące zużycie: rezerwuje zadeklarowaną wartość na węźle, nawet jeśli aplikacja jej nie używa. Jeśli suma REQUESTS na wszystkich węzłach przekracza pojemność, pod nie zostanie uruchomiony — mimo WOLNEJ pamięci, bo jest zarezerwowana, a nie zajęta. Poprawka: urealnić wartości żądań (zmierzyć rzeczywiste zużycie), rozważyć automatyczne skalowanie i większą liczbę mniejszych węzłów. LIMITY to osobna sprawa: określają górną granicę, a nie rezerwację. Zasada: „nie ma miejsca” w Kubernetesie znaczy „nie ma nieprzydzielonej rezerwacji”, a nie „brak wolnej pamięci”.""")
]


def fill() -> None:
    register(_T)

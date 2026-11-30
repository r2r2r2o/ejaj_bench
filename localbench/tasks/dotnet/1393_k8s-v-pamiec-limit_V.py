# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=k8s-v-pamiec-limit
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
"""k8s-v-pamiec-limit — Kubernetes: aplikacja zabijana bez błędu w dzienniku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-v-pamiec-limit", domain="kubernetes", level=5,
             tags=["statyczna"],
             title="Kubernetes: aplikacja zabijana bez błędu w dzienniku",
             prompt=(
                 "Zasób co jakiś czas restartuje się bez śladu w dzienniku aplikacji; kod kończy "
                 "się nagle, bez wyjątku. Wyjaśnij, jaki mechanizm to powoduje, i jak odróżnić "
                 "limit pamięci kontenera od presji pamięci na węźle i roli request."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zabity", "zabi", "ubicie", "oob", "brak pamięci", "brak pamieci", "przekroczenie limitu"],
                 ["żądani", "zadan", "request", "gwarantowan", "przydział", "przydzial", "rezerwacj"],
                 ["143", "137", "sygnał", "sygnal", "wyjścia", "wyjscia", "ostatni stan", "powód zakończenia", "powod zakonczenia"],
                 ["próg", "prog", "wolniejsz", "średni", "sredni", "narast", "szczyt", "profiluj"],
             ]),
             solution=("Limit memory kontenera może przy presji pamięci doprowadzić do OOMKilled; "
                       "sprawdź ostatni stan, powód zakończenia i kod 137 oraz zdarzenia. Request to "
                       "wartość używana przy planowaniu, nie drugi sufit: samo przekroczenie request "
                       "nie zabija procesu. Przy MemoryPressure kubelet może wyeksmitować Pod, "
                       "uwzględniając m.in. priorytet i zużycie względem żądania; scheduler wybiera "
                       "węzeł, a nie usuwa działającego Poda. Profiluj rzeczywiste zużycie i szczyt."),
             expect="""OOMKilled i cgroup to co innego niż eviction przez kubelet; request nie jest limitem zużycia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zabity, zabi, ubicie, oob, brak pamięci, brak pamieci, przekroczenie limitu, 143, 137, sygnał, sygnal, wyjścia, wyjscia, ostatni stan, powód zakończenia, powod zakonczenia, próg, prog, wolniejsz, średni, sredni, narast, szczyt, profiluj.""")
]


def fill() -> None:
    register(_T)

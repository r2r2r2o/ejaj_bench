# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-h-env-arg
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
"""docker-h-env-arg — Docker: ARG a ENV (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-env-arg", domain="docker", level=4, tags=["edge", "statyczna"],
             title="Docker: ARG a ENV (hard)",
             prompt=(
                 "Chcesz przekazać wersję aplikacji do budowania obrazu i mieć ją dostępną "
                 "w uruchomionym kontenerze. Wyjaśnij różnicę między `ARG` i `ENV` oraz co zostaje "
                 "w obrazie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tylko w czasie budowania", "czas budowania", "build-time", "nie jest dostępny w", "nie trafia do kontenera"],
                 ["runtime", "uruchomieni", "w kontenerze", "w czasie działania"],
                 ["histori", "warstw", "dokumentacj", "docker history", "inspekcj"],
                 ["przedefiniow", "nadpisz", "nadpisuje", "można zmienić", "moze zmienic", "podczas docker run"],
             ]),
             solution=(
                 "`ARG` istnieje TYLKO w czasie budowania i nie trafia do uruchomionego kontenera; "
                 "`ENV` jest zapisany w obrazie i widoczny w runtime. Wartości ARG zostają w "
                 "HISTORII obrazu (`docker history`), więc nie nadają się na sekrety. ENV można "
                 "PRZEDEFINIOWAĆ przy `docker run -e`, ARG — nie po zbudowaniu."
             ),
             expect="""ARG tylko build-time (i w historii!), ENV w runtime i nadpisywalny przy run.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przedefiniow, nadpisz, nadpisuje, można zmienić, moze zmienic, podczas docker run.""")
]


def fill() -> None:
    register(_T)

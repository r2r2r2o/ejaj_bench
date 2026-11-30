# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-pulapka-latest-tag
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
"""docker-pulapka-latest-tag — Docker: pułapka tagu `latest` i pinned wersji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-pulapka-latest-tag", domain="docker", kind="text", level=2,
             tags=["statyczna", "edge"],
             title="Docker: pułapka tagu `latest` i pinned wersji",
             prompt=("Dlaczego `FROM python:latest` w produkcji jest złym pomysłem? Co się dzieje "
                     "przy `docker build` za pół roku i jak to naprawić? Wspomnij o digest."),
             max_tokens=900,
             evaluator=must_have([
                 ['przesuwa', 'przesuw', 'wskazuje na najnowsze', 'nie jest powtarzalny', 'niepowtarzaln'],
                 ['konkretną wersję', 'konkretna wersje', 'pinuj', 'przypnij'],
                 ['nigdy się nie zmienia', 'nie zmienia sie', 'niezmienn', 'sha256'],
                 ['zależy od dnia', 'zalezy od dnia', 'inny obraz', 'rozjedzie', 'w innym czasie'],
             ]),
             expect="`latest` to tylko domyślna etykieta, która przesuwa się przy nowych wydaniach — "
                    "ten sam Dockerfile za pół roku zbuduje inny obraz (może z innym Pythonem i "
                    "innymi bibliotekami). Pinuj konkretny tag (`python:3.12.7-slim`) albo digest "
                    "(`python@sha256:...`), który jest niezmienny.",
             solution="latest wskazuje na najnowsze wydanie i przesuwa się — build za pół roku da inny "
                      "obraz, więc wynik nie jest powtarzalny. Pinuj konkretną wersję (python:3.12.7-slim) "
                      "lub digest sha256, który nigdy się nie zmienia.")
]


def fill() -> None:
    register(_T)

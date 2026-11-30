# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-build-cache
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
"""docker-build-cache — Docker: cache warstw w praktyce (jak nie przebudowywać wszystkiego)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-build-cache", domain="docker", kind="text", level=2,
             tags=["statyczna"],
             title="Docker: cache warstw w praktyce (jak nie przebudowywać wszystkiego)",
             prompt=("Dockerfile robi `COPY . .` przed `RUN pip install -r requirements.txt`. Każda "
                     "zmiana w kodzie powoduje ponowną instalację wszystkich paczek. Wyjaśnij dlaczego "
                     "i podaj poprawną kolejność instrukcji oraz rolę `.dockerignore`."),
             max_tokens=1000,
             evaluator=must_have([
                 ['unieważnia', 'uniewaznia', 'psuje cache', 'trafia cała warstwa', 'zmienia sie kontekst'],
                 ['najpierw zależności', 'najpierw zaleznosci', 'przed kopiowaniem kodu', 'requirements przed'],
                 ['kontekst', 'kontekstu', 'wysyła mniej', 'wysyla mniej', 'mniejszy kontekst'],
                 ['rzedko', 'rzadko', 'stabiln', 'nie zmieniają się', 'nie zmieniaja sie'],
             ]),
             expect="""`COPY . .` tworzy warstwę z całym kodem — zmiana jednego pliku unieważnia cache wszystkich kolejnych instrukcji, w tym `pip install`. Kolejność: najpierw `COPY requirements.txt`, potem `RUN pip install`, a na końcu `COPY . .`. `.dockerignore` zmniejsza kontekst builda (bez .git, node_modules, __pycache__).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: najpierw zależności, najpierw zaleznosci, przed kopiowaniem kodu, requirements przed, rzedko, rzadko, stabiln, nie zmieniają się, nie zmieniaja sie.""",
             solution='COPY . . przed pip install sprawia, że każda zmiana kodu unieważnia cache instalacji. Poprawnie: najpierw zależności — COPY requirements.txt . , potem RUN pip install -r requirements.txt , na końcu COPY . . ; warstwa z paczkami zostaje w cache, bo zależności zmieniają się rzadko. .dockerignore wycina .git, node_modules i __pycache__ z kontekstu, więc wysyła mniej danych, a przebudowa unieważnia mniej warstw.')
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-h-zdrowie-kontenera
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
"""docker-h-zdrowie-kontenera — Docker: HEALTHCHECK a start aplikacji (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-zdrowie-kontenera", domain="docker", level=4, tags=["edge", "statyczna"],
             title="Docker: HEALTHCHECK a start aplikacji (hard)",
             prompt=(
                 "Kontener jest oznaczony jako `unhealthy`, choć aplikacja odpowiada. Co zwykle jest "
                 "przyczyną i jak to poprawić?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["interval", "timeout", "retries", "start-period", "start period", "okres"],
                 ["start-period", "startup", "rozruch", "startuje", "wolno startuje", "długi start"],
                 ["curl", "wget", "brak w obrazie", "nie ma w obrazie", "sprawdza", "probe"],
                 ["healthcheck", "health check", "sonda", "probe"],
             ]),
             solution=(
                 "Najczęściej za krótki `start-period` albo zbyt mały `retries`/`interval` — "
                 "aplikacja startuje dłużej niż sonda czeka, więc HEALTHCHECK zgłasza porażkę, "
                 "zanim serwer wstanie. Druga częsta przyczyna: polecenie sondy (`curl`, `wget`) "
                 "nie istnieje w obrazie (np. distroless/slim) i zawsze zwraca błąd. Poprawka: "
                 "ustawić `start-period` na czas rozruchu, zwiększyć `retries`, użyć sondy dostępnej "
                 "w obrazie."
             ),
             expect="""Za krótki start-period/retries albo brak curl/wget w obrazie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: healthcheck, health check, sonda, probe.""")
]


def fill() -> None:
    register(_T)

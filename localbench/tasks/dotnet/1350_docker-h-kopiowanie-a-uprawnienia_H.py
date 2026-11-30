# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-h-kopiowanie-a-uprawnienia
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
"""docker-h-kopiowanie-a-uprawnienia — Docker: kolejność USER i COPY (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-kopiowanie-a-uprawnienia", domain="docker", level=4, tags=["edge", "statyczna"],
             title="Docker: kolejność USER i COPY (hard)",
             prompt=(
                 "W Dockerfile masz `USER appuser` przed `COPY --chown=appuser:appuser . .`, ale "
                 "aplikacja nie potrafi utworzyć pliku w katalogu roboczym. Co jest nie tak?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['właściciela plików', 'wlasciciela plikow', 'ustawia właściciela', 'owner'],
                 ['prawa zapisu', 'prawo zapisu', 'uprawnień do tego katalogu', 'uprawnien do tego katalogu'],
                 ['katalogu nadrzędnego', 'katalogu nadrzednego', 'katalog nadrzędny', 'parent'],
                 ['własnością roota', 'wlasnoscia roota', 'jako root', 'root'],
             ]),
             solution=(
                 "`USER` zmienia tylko kontekst wykonywania kolejnych instrukcji, ale sam katalog "
                 "(np. `/app` utworzony przez `WORKDIR`) pozostaje własnością roota. `COPY` z "
                 "`--chown` ustawia właściciela plików, ale nie daje prawa zapisu do samego katalogu "
                 "nadrzędnego — a zapis wymaga uprawnień do tego katalogu. Rozwiązanie: `RUN mkdir -p` "
                 "+ `chown` na katalogu (przed zmianą USER) albo kopiowanie z `--chown` i "
                 "dodatkowym `chown` katalogu."
             ),
             expect="COPY --chown ustawia właściciela plików, ale nie daje prawa zapisu do katalogu nadrzędnego; katalog pozostaje własnością roota — trzeba chown na katalogu nadrzędnym.")
]


def fill() -> None:
    register(_T)

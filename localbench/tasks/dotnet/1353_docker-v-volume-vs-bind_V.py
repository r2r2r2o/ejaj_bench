# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-v-volume-vs-bind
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
"""docker-v-volume-vs-bind — Docker: volume czy bind mount (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-volume-vs-bind", domain="docker", level=5, tags=["statyczna"],
             title="Docker: volume czy bind mount (very hard)",
             prompt=(
                 "Dane bazy w kontenerze znikają po `docker compose down`. Jak dobrać sposób "
                 "trwałości danych i czym różnią się dostępne mechanizmy?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["volume", "wolumen", "named volume"],
                 ["bind", "bind mount", "katalog hosta", "katalogu hosta", "montowanie katalogu"],
                 ["zarządz", "zarzadza", "docker zarządza", "docker zarzadza", "przenośn", "przenosn"],
                 ["host", "ścieżk", "sciezk", "zależ od systemu", "zalezy od systemu"],
                 ["uprawnie", "uprawnienia", "uid", "właściciel", "wlasciciel", "wolumen"],
             ]),
             solution=(
                 "Dane znikają, bo zapisują się w warstwie zapisywalnej kontenera, która żyje tyle "
                 "co kontener. Trwałość: VOLUME (nazwany wolumen) — Docker ZARZĄDZA nim sam, jest "
                 "prZENOŚNY i nie zależy od ścieżki na HOŚCIE; bind mount — wskazujesz ścieżkę na "
                 "hoście, wygodny w rozwoju, ale zależny od systemu i zwykle sprawia problemy z "
                 "UPRAWNIENIAMI (uid w kontenerze vs host). Do danych produkcyjnych: nazwany "
                 "wolumen albo wolumen sterownika (np. EBS); bind mount raczej do kodu w dev."
             ),
             expect="Named volume zarządzany przez Dockera; bind mount zależny od hosta i uprawnień.")
]


def fill() -> None:
    register(_T)

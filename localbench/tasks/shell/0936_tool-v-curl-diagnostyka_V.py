# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-v-curl-diagnostyka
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
"""tool-v-curl-diagnostyka — Narzędzia: żądanie HTTP kończy się tajemniczo

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-curl-diagnostyka", domain="narzedzia", level=5,
             title="Narzędzia: żądanie HTTP kończy się tajemniczo",
             prompt=(
                 "Żądanie zwraca pustą odpowiedź albo dziwny kod, a narzędzie nie mówi nic więcej. "
                 "Opisz, jak zebrać pełną diagnostykę jednym poleceniem."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["-v", "verbose", "szczegół"],
                 ["nagłówk", "header"],
                 ["tls", "ssl", "certyfikat", "handshake"],
                 ["przekierowan", "redirect", "-l"],
                 ["kod", "status", "http_code"],
                 ["czas", "time", "łączeni", "connect"],
             ]),
             solution=(
                 "Tryb `-v` (albo `--trace`) pokazuje pełną wymianę: NA-GŁÓWKI żądania i "
                 "odpowiedzi, etap połączenia i ewentualny błąd TLS. Do tego `--include` dokłada "
                 "nagłówki do treści, a `-L` ujawnia PRZEKIEROWANIA — bez niego widzisz tylko 3xx i "
                 "puste ciało. Diagnostykę zamyka `--write-out` z KODEM statusu oraz CZASAMI "
                 "(łączenie, pierwszy bajt, całość), co od razu mówi, czy problem jest w sieci, w "
                 "TLS, czy w aplikacji. Dopiero te trzy warstwy razem dają pełny obraz."
             ),
             expect="-v pokazuje nagłówki i TLS; -L przekierowania; --write-out z kodami i czasami.")
]


def fill() -> None:
    register(_T)

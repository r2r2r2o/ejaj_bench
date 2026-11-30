# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-v-awaria-tylko-pod-obciazeniem
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""bledy-v-awaria-tylko-pod-obciazeniem — Błędy: działa lokalnie, pada na produkcji (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-v-awaria-tylko-pod-obciazeniem", domain="bledy", level=5,
             tags=["edge"],
             title="Błędy: działa lokalnie, pada na produkcji (V)",
             prompt=(
                 "Testy przechodzą, u jednego użytkownika działa, a pod obciążeniem aplikacja "
                 "gubi część żądań. Wyjaśnij, dlaczego takie błędy nie wychodzą w testach, "
                 "i jak je wykrywać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wyścig", "wyscig", "race", "współbieżn", "wspolbiezn", "równoległ", "rownolegl"],
                 ["kolejnoś", "kolejnos", "przeplot", "scheduler", "niedeterministyczn", "determinist"],
                 ["obciążen", "obciazen", "wąskim gardłem", "waskim gardlem", "kolejk", "pula", "wyczerpan"],
                 ["współdzielon", "wspoldzielon", "stan", "globaln", "wspóln", "wspoln"],
                 ["powtarzaln", "reprodukc", "stres", "obciążeniow", "obciazeniow", "logowan", "śledzen", "sledzen"],
             ]),
             solution=(
                 "Pod OBCIĄŻENIEM ujawniają się błędy WSPÓŁBIEŻNOŚCI: dwa wątki wchodzą w ten sam "
                 "WSPÓŁDZIELONY STAN, a wynik zależy od PRZEPLOTU i decyzji SCHEDULERA. W teście "
                 "jednowątkowym ten przeplot nigdy nie występuje, więc błąd jest "
                 "NIEDETERMINISTYCZNY — raz przechodzi, raz nie. Drugie źródło to WYCZERPANIE "
                 "zasobów: skończona PULA połączeń, wąskie gardło, KOLEJKA pełna przy niskim ruchu "
                 "pusta. Wykrywanie: testy OBCIĄŻENIOWE (stres, wiele równoległych klientów), "
                 "wymuszanie przeplotów (wątki + bariery, `-fsanitize=thread`), ŚLEDZENIE i "
                 "LOGOWANIE z identyfikatorem żądania, metryki kolejki i puli. Kluczowe: błąd "
                 "musi być POWTARZALNY, inaczej nie da się go naprawić — trzeba go najpierw "
                 "umieć wywołać."
             ),
             expect="Wyścig na współdzielonym stanie zależny od przeplotu; wyczerpanie puli/kolejki; "
                    "wykrywanie przez testy obciążeniowe, ThreadSanitizer, śledzenie.")
]


def fill() -> None:
    register(_T)

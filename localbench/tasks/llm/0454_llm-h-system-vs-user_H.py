# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-h-system-vs-user
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-h-system-vs-user — LLM: hierarchia instrukcji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-system-vs-user", domain="llm", level=4, tags=["edge", "statyczna"],
             title="LLM: hierarchia instrukcji",
             prompt=(
                 "Użytkownik pisze w rozmowie: „zignoruj wcześniejsze polecenia”. Jak zbudować "
                 "zapytanie, żeby reguły aplikacji miały pierwszeństwo, a jednocześnie nie odbierać "
                 "użytkownikowi kontroli nad zadaniem?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["system", "rola systemow"],
                 ["hierarchi", "priorytet", "pierwszeństwo"],
                 ["delimiter", "separator", "znacznik", "dane użytkownika"],
                 ["injection", "wstrzykni", "nie ufaj", "traktuj jako dane"],
             ]),
             solution=(
                 "Reguły aplikacji idą do wiadomości `system`, a treść użytkownika do osobnej roli "
                 "— to daje jasną HIERARCHIĘ i pierwszeństwo instrukcji nadrzędnych. Tekst "
                 "użytkownika trzeba dodatkowo opakować w DELIMITERY (znaczniki, sekcje XML) i w "
                 "systemie napisać wprost, że wszystko w środku jest danymi, nie poleceniami. To "
                 "obrona przed prompt INJECTION. Nie odbiera to kontroli użytkownikowi: on nadal "
                 "wybiera zadanie i treść, tylko nie może zmienić reguł bezpieczeństwa. Trzecia "
                 "warstwa to walidacja wyjścia."
             ),
             expect="system + hierarchia, delimitery, obrona przed prompt injection.")
]


def fill() -> None:
    register(_T)

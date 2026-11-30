# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-u-blad-niedeterministyczny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""debug-u-blad-niedeterministyczny — Debug: błąd raz na 10 000 żądań (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-u-blad-niedeterministyczny", domain="debug", level=6, tags=["statyczna"],
             title="Debug: błąd raz na 10 000 żądań (ultra hard)",
             prompt=(
                 "Raz na 10 tysięcy żądań pojawia się niepoprawna odpowiedź. Jak podejść do "
                 "problemu, którego nie da się powtórzyć na żądanie?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["logging", "log", "strukturaln", "korelacj", "trace id", "identyfikator żądania"],
                 ["reprodukcj", "odtworzen", "deterministycz", "ziarno", "seed", "powtarzaln"],
                 ["izolacj", "bisect", "zawęzi", "zawezi", "wyklucz", "eksperyment"],
                 ["wyścig", "wyscig", "race", "kolejność", "kolejnosc", "współbieżn", "wspolbiezn"],
                 ["metryk", "dash", "alert", "próbk", "probk", "statystyk"],
                 ["obciążeni", "obciazeni", "stres", "chaos", "wstrzykiw", "inject"],
             ]),
             solution=(
                 "Zbierać pełny kontekst: LOGI STRUKTURALNE z identyfikatorem korelacji (trace id) "
                 "żądania, żeby porównać udane i nieudane przypadki. Szukać wzorca (ten sam "
                 "użytkownik? czas? wersja?) i dążyć do REPRODUKCJI z ustalonym ziarnem. Dalej "
                 "IZOLACJA — bisect po komponentach i eksperymenty — oraz sprawdzenie WYŚCIGU i "
                 "zależności od KOLEJNOŚCI, bo to typowa przyczyna niedeterminizmu. Wsparcie: "
                 "METRYKI i alerty na odsetek błędów, a do potwierdzenia test OBCIĄŻENIOWY lub "
                 "wstrzykiwanie błędów (chaos)."
             ),
             expect="""Trace id + logi strukturalne, reprodukcja z ziarnem, bisect, hipoteza wyścigu, chaos.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: metryk, dash, alert, próbk, probk, statystyk.""")
]


def fill() -> None:
    register(_T)

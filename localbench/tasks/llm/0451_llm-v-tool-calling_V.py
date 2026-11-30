# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-v-tool-calling
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""llm-v-tool-calling — Function calling: kiedy model zawodzi

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-tool-calling", domain="llm", level=5,
             title="Function calling: kiedy model zawodzi",
             prompt=(
                 "Asystent ma wybierać między dwoma narzędziami: wyszukiwaniem w bazie wiedzy i "
                 "kalkulatorem. W 30% przypadków wybiera złe narzędzie, choć opisy są poprawne. "
                 "Podaj diagnozę i trzy środki zaradcze, w tym jeden dotyczący samego wyboru narzędzia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["opis narzędzi", "description", "opis funkcji", "schemat parametr"],
                 ["kilka narzędzi", "za dużo narzędzi", "liczba narzędzi", "zawęzi", "ogranicz"],
                 ["walidacj", "schema", "json schema", "sprawdza argument"],
                 ["fallback", "odmow", "eskalacj", "pytanie do użytkownika", "dopyt"],
                 ["rutowani", "router", "klasyfikator", "dwa etapy", "najpierw wybierz"],
             ]),
             solution=(
                 "Problemem może być słabe rozpoznanie intencji i błędny wybór narzędzia mimo "
                 "poprawnych opisów. Zastosuj zewnętrzny router intencji, dobierz model na podstawie "
                 "ewaluacji wyboru narzędzia na oznaczonym zbiorze i wymuś tool_choice na podstawie "
                 "decyzji routera. Sprawdź macierz pomyłek i zmierz skuteczność zmian."
             ),
             expect="Diagnoza: błąd rozpoznawania intencji przy wyborze narzędzia. Środki: zewnętrzny router intencji, wymuszenie tool_choice według routera, ewaluacja wyboru narzędzia na oznaczonym zbiorze (macierz pomyłek).")
]


def fill() -> None:
    register(_T)

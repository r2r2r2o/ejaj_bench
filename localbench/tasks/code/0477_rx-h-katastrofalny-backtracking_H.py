# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-h-katastrofalny-backtracking
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-h-katastrofalny-backtracking — Regex: wzorzec, który się zawiesza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-h-katastrofalny-backtracking", domain="regex", level=4, tags=["edge", "statyczna"],
             title="Regex: wzorzec, który się zawiesza",
             prompt=(
                 "Prosty z pozoru wzorzec zagnieżdżonych kwantyfikatorów zawiesza walidację na "
                 "długim napisie bez dopasowania. Wyjaśnij, i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["eksponencjaln", "wykładnicz", "katastrofaln"],
                 ["zagnieżdżon", "nested", "kwantyfikator w kwantyfikatorze"],
                 ["atomow", "possessive", "grupa bez cofania", "bez cofania", "negowana klasa", "[^", "usuń zagnieżdż", "usun zagniezdz", "bez zagnieżdż", "bez zagniezdz", "re2", "^a+$"],
             ]),
             solution=(
                 "To KATASTROFALNY backtracking: zagnieżdżone kwantyfikatory dają EKSPONENCJALNĄ "
                 "liczbę ścieżek, a przy braku dopasowania silnik próbuje ich wszystkie. Im dłuższy "
                 "napis, tym gorzej — zależność nie jest liniowa. Poprawki: zamienić wzorzec tak, by "
                 "nie było ZAGNIEŻDŻENIA (np. negowana klasa znaków zamiast `.*` w środku), użyć "
                 "grup ATOMOWYCH albo kwantyfikatorów POSESSIVE, które nie oddają znaków, a w "
                 "językach, gdzie to dostępne, włączyć limit czasu dopasowania jako siatkę "
                 "bezpieczeństwa."
             ),
             expect="""Eksponencjalny backtracking; usunąć zagnieżdżenie lub użyć grup atomowych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zagnieżdżon, nested, kwantyfikator w kwantyfikatorze.""")
]


def fill() -> None:
    register(_T)

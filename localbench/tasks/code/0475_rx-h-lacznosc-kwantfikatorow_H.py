# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-h-lacznosc-kwantfikatorow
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
"""rx-h-lacznosc-kwantfikatorow — Regex: zachłanność i oszczędność

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-h-lacznosc-kwantfikatorow", domain="regex", level=4, tags=["edge", "statyczna"],
             title="Regex: zachłanność i oszczędność",
             prompt=(
                 "Wzorzec dopasowuje więcej, niż powinien, gdy w tekście jest kilka znaczników tego "
                 "samego rodzaju. Wyjaśnij mechanizm i podaj dwa sposoby naprawy."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zachłann", "greedy"],
                 ["cofanie", "backtrack", "wycofyw"],
                 # Sam znak „?” jest w treści zadania i trafiał w dowolną odpowiedź typu „?x?”
                 # (punkt za śmieć). Liczy się NAZWA trybu albo pełna postać kwantyfikatora.
                 ["leniw", "lazy", "*?", "+?", "??", "minimaln"],
                 ["zakazany", "negowana klasa", "nie może zawierać", "[^"],
             ]),
             solution=(
                 "Domyślnie kwantyfikator jest ZACHŁANNY: bierze jak najwięcej, a dopiero potem, "
                 "przez COFANIE (backtracking), oddaje znaki, żeby dopasować resztę wzorca — "
                 "dlatego para znaczników łapie wszystko między pierwszym i ostatnim. Poprawka "
                 "pierwsza: wersja LENIWA z `?` po kwantyfikatorze, która bierze minimum. Poprawka "
                 "druga, zwykle lepsza: ZAKAZANA KLASA znaków, czyli `[^>]` zamiast `.` — wtedy "
                 "dopasowanie w ogóle nie może przeskoczyć znacznika i cofanie nie jest potrzebne."
             ),
             expect="Zachłanność + backtracking; wersja leniwa albo negowana klasa.")
]


def fill() -> None:
    register(_T)

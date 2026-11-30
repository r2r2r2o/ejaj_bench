# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-v-petla-zagniezdzona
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""logo-v-petla-zagniezdzona — Logo: pętla w pętli — liczba odcinków

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-v-petla-zagniezdzona", domain="logo", level=5,
             title="Logo: pętla w pętli — liczba odcinków",
             prompt=(
                 "Program zewnętrzną pętlę wykonuje czterokrotnie, a w każdej iteracji trzykrotnie "
                 "rysuje bok i skręca o sto dwadzieścia stopni, po czym obraca się o dziewięćdziesiąt "
                 "stopni. Policz odcinki i opisz kształt."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["12", "dwanaście"],
                 ["cztery trójkąty", "4 trójkąty", "trójkąt"],
                 ["120", "trójkąt równoboczny"],
                 ["kwadrat", "obrót o 90"],
                 ["punkt startu", "pokryw", "zamkni"],
             ]),
             solution=(
                 "Powstanie 12 odcinków, bo pętle mnożą się: cztery obroty zewnętrzne razy trzy "
                 "boki wewnętrzne. Każda iteracja wewnętrzna rysuje trójkąt równoboczny (skręt 120 "
                 "stopni domyka trójkąt), a obrót o 90 stopni po każdej figurze rozkłada cztery "
                 "trójkąty na planie kwadratu. Suma skrętów się bilansuje, więc żółw wraca do punktu "
                 "startu, a kontury częściowo się pokrywają — figura jest zamknięta, choć nie jest "
                 "jednym wielokątem."
             ),
             expect="""12 odcinków: 4 x 3; cztery trójkąty równoboczne rozłożone co 90 stopni.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 120, trójkąt równoboczny, kwadrat, obrót o 90, punkt startu, pokryw, zamkni.""")
]


def fill() -> None:
    register(_T)

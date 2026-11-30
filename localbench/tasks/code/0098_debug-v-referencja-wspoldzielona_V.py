# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-v-referencja-wspoldzielona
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
"""debug-v-referencja-wspoldzielona — Debug: współdzielona referencja w macierzy (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-referencja-wspoldzielona", domain="debug", level=5, tags=["statyczna"],
             title="Debug: współdzielona referencja w macierzy (very hard)",
             prompt=(
                 "`m = [[0]*3]*3; m[0][0] = 1` — zmienia się CAŁA pierwsza kolumna.\n"
                 "a) Dlaczego?\n"
                 "b) Jak zbudować macierz poprawnie?\n"
                 "c) Jak wykryć taki błąd przed uruchomieniem?\n"
                 "d) Czy `[[0]*3 for _ in range(3)]` jest poprawne? Uzasadnij."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["referencj", "ten sam obiekt", "współdziel", "wspoldziel", "płytk", "plytk"],
                 ["range", "składan", "skladan", "comprehension"],
                 ["analiz", "code review", "przegląd", "przeglad", "statyczn", "ast"],
                 ["poprawne", "nowa lista", "nowy obiekt"],
                 ["mnożeni", "mnozeni", "powiel"],
             ]),
             solution=(
                 "Mnożenie listy powiela REFERENCJĘ: wiersze są tym samym obiektem. "
                 "Poprawne jest `[[0]*3 for _ in range(3)]`, bo każda iteracja tworzy "
                 "nową listę. Przed uruchomieniem ANALIZA statyczna lub przegląd kodu "
                 "wykryje mnożenie zewnętrznej listy zawierającej mutowalny obiekt. "
                 "Po uruchomieniu można dodatkowo sprawdzić `m[0] is m[1]`. "
                 "Deepcopy całej współdzielonej macierzy zachowuje współdzielenie wierszy."
             ),
             expect="""Mnożenie powiela referencje; osobne listy w comprehension; analiza statyczna.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: poprawne, nowa lista, nowy obiekt.""")
]


def fill() -> None:
    register(_T)

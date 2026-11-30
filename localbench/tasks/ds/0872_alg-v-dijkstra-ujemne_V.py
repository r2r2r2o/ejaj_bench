# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-v-dijkstra-ujemne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""alg-v-dijkstra-ujemne — Algorytmy: najkrótsza ścieżka z ujemną krawędzią

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-dijkstra-ujemne", domain="algorytmy", level=5,
             tags=["statyczna"],
             title="Algorytmy: najkrótsza ścieżka z ujemną krawędzią",
             prompt=(
                 "Graf ma jedną krawędź o ujemnej wadze i nie zawiera cykli ujemnych. Wyjaśnij, "
                 "dlaczego klasyczny algorytm najkrótszej ścieżki może dać błędny wynik i który "
                 "algorytm jest tu poprawny. Podaj nazwy obu."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dijkstr", "dijkstry"],
                 ["zachłann", "zachlan", "greedy", "zakłada", "nie ujemn"],
                 ["bellman", "ford"],
                 ["relaksacj", "v-1", "powtórz", "wielokrotn"],
                 ["ujemn", "negative"],
                 ["cykl", "cycle", "wykry"],
             ]),
             solution=(
                 "DIJKSTRA zakłada, że wagi są NIEUJEMNE: gdy zdejmie wierzchołek z kolejki, "
                 "traktuje jego dystans jako ostateczny — a UJEMNA krawędź może ten dystans "
                 "jeszcze poprawić, więc wynik jest błędny. Poprawny jest BELLMAN-FORD: wykonuje "
                 "V−1 rund RELAKSACJI wszystkich krawędzi, więc ujemna waga zostanie uwzględniona. "
                 "Dodatkowo po tych rundach jedna extra relaksacja wykrywa CYKL UJEMNY."
             ),
             expect="Dijkstra zakłada nieujemne wagi; Bellman-Ford z relaksacją V-1 i detekcją cyklu.")
]


def fill() -> None:
    register(_T)

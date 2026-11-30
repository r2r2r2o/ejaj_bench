# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-v-heap-k-ty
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
"""alg-v-heap-k-ty — Algorytmy: k-ty największy element w strumieniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-heap-k-ty", domain="algorytmy", level=5,
             tags=["statyczna"],
             title="Algorytmy: k-ty największy element w strumieniu",
             prompt=(
                 "Dane przychodzą strumieniem i nie mieszczą się w pamięci, a po każdej porcji "
                 "trzeba znać k-ty największy element. Opisz strukturę danych, która to "
                 "rozwiązuje, i podaj jej złożoności."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kopiec", "heap", "sterta"],
                 ["min", "najmniejsz", "odwrócon", "odwrocon"],
                 ["k element", "rozmiar k", "rozmiaru k", "k-element"],
                 ["log", "logarytm", "O(k)"],
                 ["odrzuc", "wyrzuc", "usuń korzeń", "usun korzen", "porównaj z korzeniem"],
             ]),
             solution=(
                 "KOPIEC MINIMALNY o ROZMIARZE K (K ELEMENTÓW): korzeń trzyma najmniejszy z "
                 "dotychczasowych k największych, czyli dokładnie k-ty największy. Nowy element porównujemy z "
                 "KORZENIEM — jeśli jest mniejszy, ODRZUCAMY go; jeśli większy, USUWAMY KORZEŃ "
                 "i wstawiamy nowy. Złożoność: O(LOG K) na element i O(K) pamięci, niezależnie "
                 "od długości strumienia."
             ),
             expect="""Kopiec minimalny rozmiaru k; korzeń to k-ty największy, O(log k).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odrzuc, wyrzuc, usuń korzeń, usun korzen, porównaj z korzeniem.""")
]


def fill() -> None:
    register(_T)

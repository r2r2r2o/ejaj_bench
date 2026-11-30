# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-h-oczekiwana-liczba-prob
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-h-oczekiwana-liczba-prob — Probabilistyka: ile rzutów do pierwszej szóstki (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-h-oczekiwana-liczba-prob", domain="probabilistyka",
             level=4, tags=["edge"],
             title="Probabilistyka: ile rzutów do pierwszej szóstki (H)",
             prompt=(
                 "Rzucasz kostką do momentu, aż wypadnie szóstka. Student twierdzi, że "
                 "„szóstka wypada raz na sześć rzutów, więc trzeba czekać sześć”. Kolega mówi, "
                 "że to średnia, a w praktyce bywa różnie. Policz wartość oczekiwaną i wyjaśnij, "
                 "dlaczego połowa graczy czeka KRÓCEJ niż średnia."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["6", "sześć", "szesc"],
                 ["ogoniast", "ogon", "ogon", "ogona", "asymetr", "skośn", "skosn"],
                 ["(1-p)", "(1 - p)", "1-p", "p·", "powyżej k", "suma", "szereg", "geometryczn"],
                 ["mediana", "median", "połowa", "polowa", "przeciętn"],
                 ["4", "czwartym", "czterech", "cztery"],
             ]),
             solution=(
                 "Wartość oczekiwana liczby prób do pierwszego sukcesu w schemacie Bernoulliego "
                 "wynosi 1/p, czyli 1/(1/6) = 6 rzutów. Ale rozkład jest O GONIASTYM (SKOŚNY): "
                 "połowa graczy (MEDIANA) kończy W CZWARTYM rzucie albo wcześniej, bo "
                 "P(X ≤ 4) = 1 − (5/6)⁴ ≈ 0,518. To nie sprzeczność — tak wygląda rozkład "
                 "geometryczny: krótkie serie są częste, a rzadkie bardzo długie serie ciągną "
                 "ŚREDNIĄ w górę. Wyprowadzenie: P(X = k) = (1−p)^(k−1) · p, a suma "
                 "SUMA k·P(X=k) po wszystkich k daje 1/p. Inaczej: E[X] = 1 + (1−p)·E[X] → "
                 "E[X] = 1/p (po pierwszej próbie wracamy do stanu wyjścia z prawdopodobieństwem "
                 "porażki). Wniosek praktyczny: „średnio sześć” nie znaczy „sześć za każdym "
                 "razem” — typowy (medianowy) przypadek jest o połowę krótszy, a co dziesiąty "
                 "gracz czeka ponad 13 rzutów. To samo dotyczy czasu oczekiwania na połączenie, "
                 "na zdarzenie w kolejce i na pierwszy błąd w systemie: średni czas bywa "
                 "bezużyteczny, jeśli rozkład jest ogoniasty — trzeba patrzeć na percentyle."
             ),
             expect="E[X] = 1/p = 6; rozkład ogoniasty, mediana 4 rzuty (P(X≤4) ≈ 0,52).")
]


def fill() -> None:
    register(_T)

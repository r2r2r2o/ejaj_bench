# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-u-plecak-ulamkowy-calkowity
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""alg-u-plecak-ulamkowy-calkowity — Algorytmy: dwa plecaki, dwa różne światy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-u-plecak-ulamkowy-calkowity", domain="algorytmy", level=6,
             tags=["statyczna"],
             title="Algorytmy: dwa plecaki, dwa różne światy",
             prompt=(
                 "Ten sam problem plecakowy: jeden wariant rozwiązuje się zachłannie w czasie "
                 "sortowania, drugi wymaga programowania dynamicznego, a w wersji decyzyjnej jest "
                 "NP-zupełny. Wyjaśnij różnicę i podaj złożoności obu podejść."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ulamkow", "ułamkow", "podzieln", "frakcyjn", "fractional"],
                 ["0-1", "całkowit", "calkowit", "niepodzieln", "bierz albo nie"],
                 ["stosunek", "wartość do wagi", "wartosc do wagi", "gęstość", "gestosc", "opłacaln"],
                 ["pseudowielomian", "O(nW)", "O(n·W)", "pojemnoś"],
                 ["NP", "niedeterministycz", "decyzyjn"],
             ]),
             solution=(
                 "W wersji UŁAMKOWEJ (podzielnej) przedmioty można kroić, więc zachłannie bierzemy "
                 "je po NAJLEPSZYM STOSUNKU WARTOŚCI DO WAGI, czyli po GĘSTOŚCI wartości — "
                 "złożoność O(N LOG N). W wersji 0-1 "
                 "przedmiot bierzemy w całości albo wcale, więc zachłanność ZAWODZI i potrzebne "
                 "jest programowanie dynamiczne o złożoności PSEUDOWIELOMIANOWEJ O(N·W) od "
                 "POJEMNOŚCI. Wersja DECYZYJNA („czy da się osiągnąć min. wartość”) jest "
                 "NP-ZUPEŁNA."
             ),
             expect="""Ułamkowy: zachłannie po stosunku O(n log n); 0-1: DP O(nW), decyzyjny NP.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stosunek, wartość do wagi, wartosc do wagi, gęstość, gestosc, opłacaln.""")
]


def fill() -> None:
    register(_T)

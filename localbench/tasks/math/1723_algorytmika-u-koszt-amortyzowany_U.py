# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-u-koszt-amortyzowany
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
"""algorytmika-u-koszt-amortyzowany — Algorytmika: O(1) średnio, O(n) w jednym wywołaniu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.partial_review import partial_review

_T: list[Task] = [
    Task(key="algorytmika-u-koszt-amortyzowany", domain="algorytmika",
             level=6,
             title="Algorytmika: O(1) średnio, O(n) w jednym wywołaniu (U)",
             prompt=(
                 "Dodawanie do tablicy dynamicznej jest „O(1)”, ale jedno z tysięcy dodań trwa "
                 "zauważalnie długo. Student twierdzi, że „złożoność jest stała, więc skok jest "
                 "niemożliwy”. Wyjaśnij, co znaczy koszt amortyzowany, i policz, ile pracy "
                 "przypada średnio na jedno dodanie przy podwajaniu pojemności."
             ),
             max_tokens=1050,
             evaluator=partial_review(must_have([
                 ["amortyzowan", "amortyzacj", "amortized", "uśrednion", "usrednion", "łącznie",
                  "lacznie"],
                 ["najgorsz", "najgorszy", "pesymistyczn", "pojedyncz", "jedno wywołanie"],
                 ["2", "dwóch operacj", "dwóch operacji", "dwa razy", "stał"],
                 ["kopiowan", "przepis", "przeniesien", "przenoszen", "realokacj", "realokacj"],
                 ["podwojen", "podwojen", "dwukrotn", "x2", "×2", "1,2", "współczynnik"],
             ]), 'copies'),
             solution=(
                 "Koszt amortyzowany to koszt łączny serii podzielony przez liczbę operacji, "
                 "a nie gwarancja stałego kosztu każdej z nich. Przy podwojeniu pojemności "
                 "jedno dodanie może wymagać realokacji i kopiowania O(n) elementów. "
                 "Przy pojemności początkowej 1 i n dodatnich dodaniach suma kopii jest "
                 "mniejsza niż 2n, a wraz z n zapisami całkowity koszt mniejszy niż 3n. "
                 "Dla n = 5 kopie wynoszą 1 + 2 + 4 = 7, czyli nie mniej niż n; "
                 "jeśli n jest potęgą dwóch, suma kopii wynosi n - 1. "
                 "Zatem w dowolnym takim prefiksie średni koszt amortyzowany jest stały O(1), "
                 "choć pojedyncze dodanie w najgorszym przypadku kosztuje O(n)."
             ),
             expect="""Amortyzowane O(1) = uśrednienie serii; pojedyncze dodanie może być O(n) przy realokacji. Suma kopii < 2n. Najgorszy przypadek nadal O(n).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: podwojen, podwojen, dwukrotn, x2, ×2, 1,2, współczynnik.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-h-niezalezne-nie-rozaczne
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prawd-h-niezalezne-nie-rozaczne — Prawdopodobieństwo: niezależne czy rozłączne (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.probability_result import probability_with_reason

_T: list[Task] = [
    Task(key="prawd-h-niezalezne-nie-rozaczne", domain="prawdopodobienstwo",
             level=4, tags=["edge"],
             title="Prawdopodobieństwo: niezależne czy rozłączne (H)",
             prompt=(
                 "Rzucamy kostką. Zdarzenie A: wypadła liczba parzysta (P = 1/2). "
                 "Zdarzenie B: wypadła liczba większa od 3 (P = 1/2). Student twierdzi, że skoro "
                 "P(A ∩ B) = 1/2 · 1/2, to zdarzenia są rozłączne, bo nie mogą zajść razem. "
                 "Gdzie jest błąd i czym różni się „rozłączne” od „niezależne”?"
             ),
             max_tokens=900,
             evaluator=probability_with_reason(1, 3, [
                 ["{4, 6}", "4, 6", "4 i 6", "czwórk", "czwork"],
                 ["rozłączn", "rozlaczn", "wykluczaj"],
                 ["jednocześnie", "jednoczesn", "naraz", "oba naraz", "łącznie", "lacznie"],
                 ["pustym", "zbiorem pustym", "pusty", "zero"],
             ]),
             solution=(
                 "Błąd jest w pierwszym kroku: P(A ∩ B) NIE wynosi 1/2 · 1/2 — ten wzór wolno "
                 "stosować tylko wtedy, gdy zdarzenia są NIEZALEŻNE, a student właśnie z niego "
                 "wnioskuje o niezależności (błędne koło). Część wspólna to liczby parzyste "
                 "większe od 3, czyli {4, 6} — dwa wyniki z sześciu, więc P(A ∩ B) = 2/6 = 1/3. "
                 "Skoro 1/3 ≠ 1/4, zdarzenia NIE SĄ niezależne (wiedza, że wypadło coś "
                 "większego od 3, podnosi szansę parzystości z 1/2 do 2/3). Za to z pewnością "
                 "nie są ROZŁĄCZNE: rozłączne znaczą, że nie mogą zajść JEDNOCZEŚNIE, czyli ich "
                 "część wspólna jest zbiorem PUSTYM. Tutaj część wspólna jest "
                 "niepusta ({4, 6}), a prawdopodobieństwo wynosi 1/3. "
                 "Rozłączność to brak wspólnych wyników, "
                 "niezależność to brak wpływu jednego zdarzenia na drugie. Dodatkowo przy "
                 "dodatnich prawdopodobieństwach zdarzenia rozłączne są zawsze ZALEŻNE: "
                 "zajście jednego wyklucza drugie, czyli informuje o nim wszystko."
             ),
             expect="""Błąd: P(A∩B)=2/6=1/3, nie 1/4. Rozłączne = część wspólna pusta; niezależne = brak wpływu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: {4, 6}, 4, 6, 4 i 6, czwórk, czwork, jednocześnie, jednoczesn, naraz, oba naraz, łącznie, lacznie, pustym, zbiorem pustym, pusty, zero.""")
]


def fill() -> None:
    register(_T)

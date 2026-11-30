# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-v-amortyzowany-koszt
# verifier_kind=consistency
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
"""ds-v-amortyzowany-koszt — Struktury: pojedyncze dodanie trwa długo, średnio jest szybko

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-v-amortyzowany-koszt", domain="struktury_danych", level=5,
             tags=["statyczna"],
             title="Struktury: pojedyncze dodanie trwa długo, średnio jest szybko",
             prompt=(
                 "Dokładanie elementów na koniec raz trwa błyskawicznie, a raz wyraźnie dłużej — "
                 "coraz rzadziej, ale odczuwalnie. Wyjaśnij, jak liczyć koszt takiej operacji i "
                 "dlaczego uśrednienie jest tu uzasadnione."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["amortyzowan", "uśrednion", "usrednion", "średni koszt", "sredni koszt"],
                 ["podwojen", "dwukrotn", "zwielokrotn", "dwukrotnie", "rozmiar", "pojemnośc", "pojemnosc"],
                 ["przepisan", "kopiowan", "przeniesien", "przepisujemy", "kopiujemy"],
                 ["stał", "staly", "o(1)", "suma", "szereg", "ciąg geometryczn", "ciag geometryczn"],
             ]),
             solution=(
                 "Operacja ma koszt chwilowy duży (gdy trzeba PRZEPISAĆ wszystkie elementy do "
                 "nowego, większego obszaru) i mały (gdy jest miejsce). Przy strategii "
                 "PODWOJENIA pojemności przepisania zdarzają się coraz rzadziej: n dodawań to "
                 "przepisania o łącznym rozmiarze 1+2+4+…+n, czyli SZEREG GEOMETRYCZNY, którego "
                 "SUMA jest mniejsza od 2n. Dzieląc przez n otrzymujemy koszt AMORTYZOWANY, czyli "
                 "UŚREDNIONY na operację, STAŁY — dlatego uzasadnione jest mówienie o czasie "
                 "stałym. Warunek: zwielokrotnianie, a nie dodawanie stałej porcji (wtedy koszt "
                 "amortyzowany jest LINIOWY). Praktyka: planując pojemność, warto rezerwować z "
                 "góry, gdy znamy rozmiar; skoków nie da się uniknąć bez rezerwy."
             ),
             expect="""Rzadkie przepisania o sumie geometrycznej; koszt amortyzowany stały przy podwajaniu, liniowy przy stałym kroku.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: podwojen, dwukrotn, zwielokrotn, dwukrotnie, rozmiar, pojemnośc, pojemnosc.""")
]


def fill() -> None:
    register(_T)

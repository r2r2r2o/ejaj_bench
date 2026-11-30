# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-v-dax-ignorowanie-filtru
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
"""pbi-v-dax-ignorowanie-filtru — Power BI: udział procentowy liczony w złym mianowniku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-v-dax-ignorowanie-filtru", domain="powerbi", level=5,
             tags=["statyczna"],
             title="Power BI: udział procentowy liczony w złym mianowniku",
             prompt=(
                 "Miara udziału dzieli wartość przez sumę, ale po dodaniu podziału na kategorię "
                 "wynik wynosi zawsze sto procent. Wyjaśnij, dlaczego granica ulega zawężeniu i "
                 "jak uzyskać niezmienną podstawę odniesienia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zawęż", "zawez", "zwęż", "zwez", "nakład", "naklad", "zwęża", "zweza"],
                 ["usuń", "usun", "wyczysc", "wyczyść", "ignoruj", "all", "removefilters", "reset"],
                 ["mianownik", "całośc", "calosc", "całej tabeli", "calej tabeli", "globaln", "wszystkie kategori"],
                 ["licznik", "iloraz", "stosunek", "ta sama licz", "tę samą licz", "te sama licz"],
             ]),
             solution=(
                 "Licznik i mianownik reagują na ten sam KONTEKST: po podziale na kategorię "
                 "kontekst ZAWĘŻA się do jednej kategorii, więc mianownik jest równy licznikowi "
                 "i wynik to sto procent. Rozwiązanie: w mianowniku USUNĄĆ z kontekstu tę część, "
                 "która ma nie obowiązywać — wyczyścić filtry (całkowicie albo tylko z kolumny "
                 "kategorii) i dopiero policzyć sumę; wtedy mianownik jest stałą CAŁOŚCIĄ, a "
                 "licznik dalej reaguje na kategorię. Ważne szczegóły: usunięcie filtru z jednej "
                 "kolumny, a nie z całej tabeli, oraz policzenie mianownika w tej samej epoce "
                 "danych, inaczej wynik bywa lekko przekrzywiony. To samo dotyczy „udziału w "
                 "grupie produktów”: czyści się kategorię, ale zostawia filtr grupy."
             ),
             expect="""Licznik i mianownik reagują na ten sam filtr; wyczyścić kontekst w mianowniku dla stałej całości.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zawęż, zawez, zwęż, zwez, nakład, naklad, zwęża, zweza.""")
]


def fill() -> None:
    register(_T)

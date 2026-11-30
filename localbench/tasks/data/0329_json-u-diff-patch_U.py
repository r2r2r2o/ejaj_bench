# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-u-diff-patch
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
"""json-u-diff-patch — Różnica między dokumentami i jej odwracalność

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="json-u-diff-patch", domain="json", level=6,
             title="Różnica między dokumentami i jej odwracalność",
             prompt=(
                 "Masz dwie wersje dokumentu JSON. Porównaj dwa standardowe formaty łatek IETF "
                 "przeznaczone do aktualizacji takich dokumentów. Wyjaśnij, jak zastosować łatkę do "
                 "wersji bazowej, co może pójść nie tak przy zmianie tablic lub niezgodnej wersji "
                 "bazowej i czego potrzeba, żeby cofnąć aktualizację."
             ),
             max_tokens=750,
             # F0483: operacja test chroni WARUNEK, ale nie zachowuje nadpisanych
             # wartości — ta sama łatka replace prowadzi z różnych baseline do
             # tego samego wyniku. Rollback wymaga starych wartości / baseline.
             evaluator=reject_specific_claim(must_have([
                 ["json patch", "rfc 6902"],
                 ["merge patch", "7396", "7386"],
                 ["indeks", "kolejność operacji", "całej tablic", "w całości", "pozycj"],
                 ["niejednoznaczn", "konflikt", "nie da się odtworzyć"],
                 ["baseline", "stare wartości", "starych wartości", "poprzednią wersję", "zapis poprzedni",
                  "zachować bazę", "kopię bazową", "wersję bazową", "odwrotną łatkę"],
                 ["test", "sprawdzeni warunk", "if-match", "etag", "hash wersji", "identyfikator wersji"],
             ]), ["latka jest odwracalna", "latka dzieki test.*odwracalna",
                   "test czyni ja odwracalna", "test zapewnia odwracalnosc"]),
             solution=(
                 "Służą do tego dwa standardy. JSON Patch (RFC 6902) to lista operacji "
                 "add/remove/replace/move/copy/test — daje pełną kontrolę i operację `test`, czyli "
                 "sprawdzenie warunku, które może wykryć niezgodną wersję bazową. Sam `test` nie "
                 "gwarantuje odwracalności: nie zapisuje automatycznie nadpisanych wartości, a ta sama "
                 "łatka replace prowadzi z RÓŻNYCH BASELINE do tego samego wyniku (A→B i C→B "
                 "mają identyczną łatkę). Rollback wymaga zapisanych STARYCH WARTOŚCI albo wersji "
                 "bazowej — to co innego niż odtworzenie wyniku do przodu. JSON Merge Patch (RFC 7396) "
                 "deklaratywnie aktualizuje obiekt: `null` w polu łatki usuwa to pole, a zmianę "
                 "tablicy zapisuje się przez zastąpienie jej w całości. W JSON Patch wstawienie "
                 "elementu może przesunąć indeksy kolejnych operacji i wywołać konflikt z inną bazą."
             ),
             expect="""RFC 6902 z test; test nie daje odwracalności; rollback wymaga baseline.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: merge patch, 7396, 7386, indeks, kolejność operacji, całej tablic, w całości, pozycj, niejednoznaczn, konflikt odtworzyć.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-h-sezonowosc-udajaca-trend
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""anom-h-sezonowosc-udajaca-trend — Anomalie: sezonowość udająca trend (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-h-sezonowosc-udajaca-trend", domain="anomalie", level=4,
             tags=["edge"],
             title="Anomalie: sezonowość udająca trend (H)",
             prompt=(
                 "Sprzedaż rośnie z miesiąca na miesiąc od stycznia do grudnia. Ktoś ogłasza "
                 "„stały trend wzrostowy”. Wyjaśnij, dlaczego to może być błędny wniosek, "
                 "i co trzeba zrobić, żeby odróżnić trend od sezonowości."
             ),
             max_tokens=700,
             evaluator=must_have([
                 # „sezonowość" i „trend" są w treści zadania — punkt wymaga
                 # SPOSOBU rozstrzygnięcia i nazwy cyklu
                 ["cykl roczn", "cyklu roczn", "12 miesięcy", "12 miesiecy", "roczn cykl"],
                 ["rok do roku", "roku do roku", "ten sam miesiąc", "ten sam miesiac",
                  "w kolejnych latach", "porównać lata", "porownac lata"],
                 ["odsezonow", "desezon", "średnia ruchom", "srednia ruchom", "wyrównan", "wyrownan"],
                 ["jeden rok", "jednego roku", "w obrębie roku", "w obrebie roku", "za mało",
                  "nie wystarcza"],
             ]),
             solution=(
                 "Wzrost „miesiąc do miesiąca” w ciągu jednego roku to najczęściej SEZONOWOŚĆ "
                 "(cykl roczny), a nie TREND. Wiele zjawisk ma szczyt w grudniu i dołek w styczniu, "
                 "więc w obrębie jednego ROKU wykres zawsze rośnie — bez względu na to, czy "
                 "cokolwiek rośnie naprawdę. Rozstrzygnięcie wymaga porównania ROK DO ROKU (ten sam "
                 "MIESIĄC w kolejnych LATACH) albo ODSEZONOWIENIA: policzenia średniej ruchomej "
                 "12-MIESIĘCZNEJ czy odjęcia wskaźnika sezonowego. Dopiero po wyrównaniu widać, "
                 "czy TREND istnieje. Wniosek z jednego roku bez odniesienia to zgadywanie."
             ),
             expect="""Wzrost w obrębie roku to zwykle sezonowość; porównanie rok do roku lub odsezonowienie (średnia 12-miesięczna) pokazuje, czy trend istnieje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cykl roczn, cyklu roczn, 12 miesięcy, 12 miesiecy, roczn cykl.""")
]


def fill() -> None:
    register(_T)

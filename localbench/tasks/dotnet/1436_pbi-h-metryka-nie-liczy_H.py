# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-h-metryka-nie-liczy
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
"""pbi-h-metryka-nie-liczy — Power BI: miara pokazuje sumę zamiast wartości dla wiersza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-h-metryka-nie-liczy", domain="powerbi", level=4,
             tags=["edge", "statyczna"],
             title="Power BI: miara pokazuje sumę zamiast wartości dla wiersza",
             prompt=(
                 "W tabeli miara pokazuje tę samą liczbę w każdym wierszu, choć oczekiwano "
                 "wartości zależnej od wiersza. Wyjaśnij, na czym polega różnica między dwoma "
                 "sposobami liczenia i jak uzyskać wartość dla wiersza."
             ),
             max_tokens=600,
             # F0519: ta sama suma w wierszach to zwykle brak ŚCIEŻKI FILTRA
             # (rozłączna tabela) — SUMX po tej samej tabeli jej nie tworzy.
             evaluator=reject_specific_claim(must_have([
                 ["kolumn", "obliczan", "kontekst wiersza", "poziomie wiersza", "zmaterializowan"],
                 ["kontekst filtru", "kontekst filtrow", "kontekstem filtru", "kontekście filtr",
                  "kontekstu filtr", "agregacj", "odpowiedź", "odpowiedz", "chwili zapytania"],
                 ["relacj", "rozłączn", "rozlaczn", "grupowani", "podział wierszy", "podzial wierszy",
                  "ścieżk", "sciezk", "nie dociera", "brak powiązania", "brak powiazania"],
             ]), ["sumx tworzy", "sumx utworzy", "sumx naprawi", "sumx naprawia",
                   "sumx zastąpi", "sumx zastepuje", "iterator tworzy relacj",
                   "iterator naprawia", "sumx wystarczy", "wystarczy przepisać",
                   "wystarczy przepisac", "naprawi wynik", "rozwiąże problem",
                   "rozwiaze problem"]),
             solution=(
                 "KOLUMNA OBLICZANA liczy się raz, na POZIOMIE WIERSZA, podczas odświeżania — "
                 "widzi tylko bieżący wiersz. MIARA liczy się w chwili zapytania w KONTEKŚCIE "
                 "FILTRÓW, czyli dla całej grupy wierszy wskazanej przez wizualizację; w tabeli "
                 "bez podziału kontekst obejmuje całą tabelę, więc w każdym wierszu pojawia się "
                 "ta sama suma. Gdy wiersze wizualizacji pochodzą z tabeli ROZŁĄCZNEJ (brak "
                 "RELACJI), filtr nie dociera i nie ma ŚCIEŻKI FILTRA — przepisanie SUM na SUMX "
                 "po tej samej tabeli NIC nie daje, bo iterator liczy tylko wiersze, które "
                 "dostał. Diagnoza: sprawdzić grupowanie, RELACJE i nadpisania filtra w mierze; "
                 "SUMX ma sens dopiero, gdy wyrażenie jest naprawdę wierszowe."
             ),
             expect="""Kolumna liczy na poziomie wiersza, miara w kontekście filtrów; iterator albo kolumna dla wartości wierszowej.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: relacj, rozłączn, rozlaczn, grupowani, podział wierszy, podzial wierszy, ścieżk, sciezk, nie dociera, brak powiązania, brak powiazania.""")
]


def fill() -> None:
    register(_T)

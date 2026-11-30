# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-h-wersjonowanie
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
"""rest-h-wersjonowanie — REST: wersjonowanie niezgodne wstecz

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-wersjonowanie", domain="rest", level=4, tags=["edge", "statyczna"],
             title="REST: wersjonowanie niezgodne wstecz",
             prompt=(
                 "Interfejs ma zmienić kształt odpowiedzi w sposób niezgodny wstecz. Porównaj "
                 "sposoby oznaczania wersji i wskaż, co trzeba zaplanować poza samym numerem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ścieżk", "/v1", "path"],
                 ["nagłówk", "accept-version", "content-type"],
                 ["zgodn wstecz", "backward", "deprecat", "wycof"],
                 ["migracj", "okres przejściowy", "dokumentacj", "klient"],
             ]),
             solution=(
                 "Trzy szkoły: wersja w ŚCIEŻCE (`/v1/zamowienia`), w NAGŁÓWKU (`Accept-Version` "
                 "albo własny nagłówek) oraz w typie nośnika (`Content-Type`). Ścieżka jest "
                 "najprostsza w routingu i cache'owaniu, nagłówek nie zaśmieca adresów, a typ "
                 "nośnika bywa najczystszy semantycznie i najtrudniejszy w obsłudze. Sam numer nie "
                 "wystarczy: trzeba zaplanować zgodność wstecz (stare wersje żyją dalej), DEPRECATION "
                 "z datą wycofania, dokumentację migracji i okres PRZEJŚCIOWY, w którym obie "
                 "wersje działają — inaczej klienci padają z dnia na dzień."
             ),
             expect="""Ścieżka/nagłówek/media type; deprecacja, migracja, okres przejściowy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nagłówk, accept-version, content-type, zgodn wstecz, backward, deprecat, wycof.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-v-flaga-stopu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""java-v-flaga-stopu — Java: wątek nie widzi, że ma przestać

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-flaga-stopu", domain="java", level=5,
             title="Java: wątek nie widzi, że ma przestać",
             prompt=(
                 "Wątek roboczy sprawdza w pętli pole logiczne i kończy pracę dopiero po "
                 "restarcie procesu. Wyjaśnij, dlaczego nie widzi zmiany, i jak to naprawić bez "
                 "kosztownej synchronizacji całości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["widocznoś", "widocznos", "visibility", "pamięc podręczn", "pamiec podreczn", "rejestr"],
                 ["volatile", "ulotn", "barier", "ogrodzen", "flus"],
                 ["kompilator", "optymalizacj", "hoist", "wyniesion", "raz odczyt", "cache"],
                 ["atomow", "atomic", "synchroniz", "lock", "bariera"],
             ]),
             solution=(
                 "Brakuje WIDOCZNOŚCI: każdy wątek może trzymać zmienną w REJESTRZE albo w "
                 "PAMIĘCI PODRĘCZNEJ i nie musi jej odczytywać ponownie. Kompilator dodatkowo "
                 "wykonuje OPTYMALIZACJĘ i WYNOSI odczyt przed pętlę, więc wątek kręci się na "
                 "starej wartości. Rozwiązanie: oznaczyć pole jako VOLATILE — wymusza odczyt z "
                 "pamięci i ustanawia BARIERĘ; nie daje jednak atomowości złożonych operacji. "
                 "Gdy potrzebny jest licznik albo warunkowa aktualizacja, użyć typu ATOMICznego "
                 "albo SYNCHRONIZACJI na małym fragmencie, a nie na całej pętli."
             ),
             expect="""Brak widoczności i wyniesienie odczytu; volatile daje widoczność, atomic dla złożonych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kompilator, optymalizacj, hoist, wyniesion, raz odczyt, cache.""")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-v-przyrostowe-ladowanie-i-duplikaty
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
"""dane-v-przyrostowe-ladowanie-i-duplikaty — Dane: ładowanie przyrostowe dubluje wiersze (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-v-przyrostowe-ladowanie-i-duplikaty", domain="dane", level=5,
             tags=["edge"],
             title="Dane: ładowanie przyrostowe dubluje wiersze (V)",
             prompt=(
                 "Hurtownia ładuje dane co godzinę, pobierając wiersze „zmienione od ostatniego "
                 "uruchomienia” po znaczniku czasu. Po miesiącu raporty pokazują zawyżone sumy, "
                 "a po ponownym uruchomieniu tego samego ładunku liczby się nie zmieniają. "
                 "Wyjaśnij mechanizm i napraw."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "powtórzen", "powtorzen", "wielokrotn", "wielokrotne"],
                 ["klucz", "klucza", "naturalny", "biznesow", "identyfikator", "id"],
                 ["wstaw", "insert", "aktualizuj", "update", "upsert", "merge", "nadpisz", "nadpisuj"],
                 ["znacznik", "timestamp", "czas", "granic", "opóźnien", "opoznien", "spóźnion", "spoznion"],
                 ["wtórn", "wtorn", "duplikat", "sum", "agregacj"],
             ]),
             solution=("Niezmienione sumy po powtórzeniu nie potwierdzają, że INSERT dubluje wiersze: "
                       "przy ponownym wstawieniu tych samych dodatnich kwot suma by wzrosła. "
                       "Nie dowodzą też pełnej idempotencji: znacznik czasu mógł przesunąć granicę "
                       "i powtórzenie mogło pobrać zero wierszy, albo raport maskuje zmiany. "
                       "Sprawdź faktyczny zestaw wejściowy, watermark, duplikaty, klucz biznesowy, "
                       "liczbę wierszy, sumy oraz transformacje raportu. Jeśli występują duplikaty, "
                       "zapewnij idempotentny UPSERT/MERGE po właściwym kluczu i wersji; dobierz "
                       "granicę odporną na opóźnienia (LSN lub okno z deduplikacją), a historyczne "
                       "duplikaty napraw po ustaleniu reguł danych."),
             expect="""Niezmieniony raport nie dowodzi ani duplikacji, ani pełnej idempotencji; zbadaj wejście, granicę, klucze i raport, zanim wybierzesz naprawę.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wstaw, insert, aktualizuj, update, upsert, merge, nadpisz, nadpisuj, wtórn, wtorn, duplikat, sum, agregacj.""")
]


def fill() -> None:
    register(_T)

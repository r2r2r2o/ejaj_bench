# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-v-replika-stare-dane
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""gcp-v-replika-stare-dane — GCP: po zapisie odczyt zwraca starą wartość

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-replika-stare-dane", domain="gcp", level=5,
             tags=["statyczna"],
             title="GCP: po zapisie odczyt zwraca starą wartość",
             prompt=(
                 "Aplikacja zapisuje rekord, a chwilę później odczyt zwraca poprzednią wersję. "
                 "Po kilku sekundach dane są już właściwe. Wyjaśnij mechanizm i jak zapewnić "
                 "odczyt własnych zapisów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["replik", "opóźnien", "opoznien", "asynchroniczn", "kopi", "dogania", "lag"],
                 ["spójn", "spojn", "consistency", "ostateczn", "siln", "gwarancj"],
                 ["własnych zapisów", "wlasnych zapisow", "read-your-writes", "sesj", "token", "znacznik"],
                 ["główn", "glown", "primary", "lider", "leader", "zapisu", "zapisy"],
                 ["poziom", "poziomy", "silniejsz", "wymusz", "opcjonaln", "wybór", "wybor"],
             ]),
             solution=(
                 "Odczyt trafił na REPLIKĘ, która jeszcze nie DOGONIŁA zapisu — replikacja jest "
                 "ASYNCHRONICZNA, więc panuje SPÓJNOŚĆ OSTATECZNA, a nie SILNA. Widać to jako "
                 "LAG repliki. Gwarancja ODCZYTU WŁASNYCH ZAPISÓW wymaga jednego z trzech "
                 "rozwiązań: (1) czytać z GŁÓWNEGO węzła przez krótki czas po zapisie; (2) użyć "
                 "SESJI/TOKENU znacznika, który mówi, jak świeże dane muszą być, żeby odczyt "
                 "został obsłużony przez wystarczająco aktualną replikę; (3) podnieść POZIOM "
                 "spójności dla wybranych odczytów. Trzeba to rozstrzygnąć ŚWIADOMIE, bo "
                 "silniejsza spójność kosztuje opóźnienie i dostępność — wybiera się POZIOM, "
                 "nie „najlepszy”, tylko właściwy dla danej operacji."
             ),
             expect="Asynchroniczna replikacja i spójność ostateczna; odczyt z głównego, token sesji lub wyższy poziom spójności.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-u-potok-danych-idempotentny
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
"""gcp-u-potok-danych-idempotentny — GCP: potok danych po restarcie liczy wszystko dwa razy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-u-potok-danych-idempotentny", domain="gcp", level=6,
             tags=["statyczna"],
             title="GCP: potok danych po restarcie liczy wszystko dwa razy",
             prompt=(
                 "Potok przetwarza strumień zdarzeń i zapisuje agregaty. Po restarcie część "
                 "zdarzeń przetworzono ponownie i sumy się zawyżyły. Opisz, jak zbudować "
                 "potok odporny na powtórzenia i spóźnione zdarzenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["idempotentn", "idempotencj", "klucz", "deduplikacj", "ten sam efekt"],
                 ["punkt", "checkpoint", "znacznik", "offset", "pozycj", "wznów", "wznow", "restart"],
                 ["spóźnion", "spoznion", "late", "okno", "watermark", "znacznik czasu", "dopuszczaln"],
                 ["agregac", "sum", "licznik", "nadpisz", "upsert", "zamiast dodawac", "zamiast dodawać"],
                 ["transakcj", "atomow", "dokładnie raz", "dokladnie raz", "przynajmniej raz", "co najmniej"],
             ]),
             solution=(
                 "Trzeba pogodzić dwie rzeczy: przetwarzanie CO NAJMNIEJ RAZ (tak działa "
                 "odbiór z kolejki) i poprawny wynik, który wymaga efektu jak DOKŁADNIE RAZ. "
                 "Klucz to IDEMPOTENCJA: zapis robimy jako UPSERT po kluczu (identyfikator "
                 "zdarzenia albo klucz agregatu i okna), a nie jako DODAWANIE do licznika — "
                 "wtedy powtórzone zdarzenie NADPISUJE ten sam efekt, a suma się nie zawyży. "
                 "Stan potoku zapisujemy w PUNKCIE KONTROLNYM (checkpoint/offset), ale sam "
                 "checkpoint nie wystarcza, bo między zapisem a checkpointem może dojść do "
                 "restartu. Dla SPÓŹNIONYCH zdarzeń ustalamy OKNO i dopuszczalne opóźnienie: "
                 "zdarzenia starsze niż WATERMARK są kierowane do poprawki, żeby nie zmieniały "
                 "wyników już opublikowanych. Tam, gdzie potrzebny jest efekt transakcyjny, "
                 "łączy się zapis stanu i wyniku w jednej ATOMOWEJ operacji."
             ),
             expect="Idempotentny upsert zamiast dodawania, checkpoint plus atomowość, okna i watermark dla spóźnionych.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-u-ładowanie-przyrostowe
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
"""hurtownia-u-ładowanie-przyrostowe — Hurtownia: ładowanie przyrostowe z CDC (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-ładowanie-przyrostowe", domain="hurtownia", level=6, tags=["statyczna"],
             title="Hurtownia: ładowanie przyrostowe z CDC (ultra hard)",
             prompt=(
                 "Źródło ma 500 mln wierszy i nie możesz ładować pełnego refreshu. Zaprojektuj "
                 "ładowanie przyrostowe z CDC: jakie kroki, jakie ryzyka i jak wykryć, że coś "
                 "zgubiłeś?"
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["cdc", "change data capture", "log zmian", "dziennik zmian", "binlog", "wal"],
                 ["znacznik", "watermark", "high water", "last modified", "updated_at", "znacznik czasu"],
                 ["idempotent", "upsert", "merge", "wstaw lub aktualizuj", "klucz naturalny"],
                 ["spóźnion", "spoznion", "out of order", "kolejno", "kolejności", "kolejnosci", "poza kolej"],
                 ["kontrol", "count", "suma kontrolna", "checksum", "rekoncyl", "uzgodnien"],
                 ["duplikat", "at-least-once", "dokładnie raz", "dokladnie raz", "dedup"],
             ]),
             solution=(
                 "Kroki: 1) czytać zmiany z CDC (log/binlog/WAL) albo po znaczniku czasu; "
                 "2) zapisywać partiami idempotentnie (upsert/MERGE po kluczu naturalnym), bo "
                 "dostawa jest zwykle at-least-once i potrafi dać duplikaty; 3) obsłużyć zmiany "
                 "spóźnione i poza kolejnością (nie gubić starszych wersji — porównywać znacznik); "
                 "4) po partii robić kontrole: liczba wierszy, suma kontrolna, rekonsyliacja z "
                 "źródłem. Wykrycie zgubionych zmian: porównanie count/checksum per dzień i alarm "
                 "przy luce w znaczniku (gap detection), plus periodyczny pełny test na wycinku."
             ),
             expect="""CDC + watermark + idempotentny upsert + kontrole count/checksum i gap detection.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: spóźnion, spoznion, out of order, kolejno, kolejności, kolejnosci, poza kolej, duplikat, at-least-once, dokładnie raz, dokladnie raz, dedup.""")
]


def fill() -> None:
    register(_T)

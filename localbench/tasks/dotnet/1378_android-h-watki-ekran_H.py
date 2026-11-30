# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-h-watki-ekran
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
"""android-h-watki-ekran — Android: praca w tle blokuje odświeżanie ekranu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-watki-ekran", domain="android", level=4,
             tags=["edge", "statyczna"],
             title="Android: praca w tle blokuje odświeżanie ekranu",
             prompt=(
                 "Aplikacja pobiera listę plików w wątku roboczym, ale ekran zamarza na czas "
                 "tej operacji. Wątki nie są przecież zablokowane. Wyjaśnij, gdzie leży "
                 "problem i jak zmienić komunikację między wątkiem roboczym a widokiem."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wątek główn", "watek glown", "ui thread", "main thread", "wątku ui"],
                 ["post", "handler", "runonuithread", "kolejk", "queue", "komunikat"],
                 ["nie wolno", "zakaz", "nie można", "nie mozna", "dotykać", "dotykac", "tylko wątek"],
                 ["join", "czeka", "blokuj", "wait", "synchronizac"],
             ]),
             solution=(
                 "Zamarza WĄTEK GŁÓWNY (UI), bo to on rysuje klatki. Wątek roboczy nie może "
                 "dotykać widoków — ale wystarczy, że wątek UI CZEKA (JOIN, latch, "
                 "future.get) na wynik, i już BLOKUJE pętlę komunikatów: klatki nie powstają. "
                 "Drugi częsty błąd to publikowanie każdego postępu osobno w ogromnej liczbie "
                 "POST-ów, co zalewa KOLEJKĘ komunikatów. Poprawnie: wątek roboczy tylko "
                 "przygotowuje dane i wrzuca JEDEN komunikat przez POST/HANDLER "
                 "(runOnUiThread), a widok aktualizuje się wyłącznie w WĄTKU GŁÓWNYM."
             ),
             expect="""Wątek UI czeka na wynik; aktualizacja widoku tylko przez post/handler.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wątek główn, watek glown, ui thread, main thread, wątku ui, nie wolno, zakaz, nie można, nie mozna, dotykać, dotykac, tylko wątek.""")
]


def fill() -> None:
    register(_T)

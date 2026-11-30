# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-h-kolekcja-nowa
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
"""mvvm-h-kolekcja-nowa — MVVM: lista w interfejsie nie reaguje na dodane elementy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-h-kolekcja-nowa", domain="mvvm", level=4,
             tags=["edge", "statyczna"],
             title="MVVM: lista w interfejsie nie reaguje na dodane elementy",
             prompt=(
                 "Po dodaniu elementów do kolekcji w modelu widoku lista na ekranie pozostaje "
                 "bez zmian, choć inne pola aktualizują się poprawnie. Wyjaśnij, jaki wymóg "
                 "musi spełniać kolekcja."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["obserwowaln", "observable", "powiadamia", "notyfikacj", "zawiadam", "zmian zawartości", "zmian zawartosci"],
                 ["podmian", "nowa kolekcj", "nowa lista", "przypisan", "cał", "cala", "wymien"],
                 ["zawartość", "zawartosc", "dodani", "usunięci", "usunieci", "element"],
                 ["powiadomien", "właściwośc kolekcj", "wlasciwosc kolekcj", "propertychanged", "zgłoś", "zglos"],
             ]),
             solution=(
                 "Widok przywiązuje się do kolekcji raz i nasłuchuje POWIADOMIEŃ O ZMIANIE "
                 "ZAWARTOŚCI — zwykła lista ich nie wysyła, więc DODANIE i USUNIĘCIE elementu "
                 "jest niewidoczne. Kolekcja musi być OBSERWOWALNA. Drugi, częstszy błąd: kod "
                 "tworzy NOWĄ listę i PRZYPISUJE ją do właściwości, licząc na odświeżenie — to "
                 "zadziała tylko wtedy, gdy właściwość też POWIADOMI o zmianie, a przy "
                 "jednokierunkowym wiązaniu widok zostaje przy starej instancji. Zasada: kolekcję "
                 "tworzy się raz i modyfikuje jej ZAWARTOŚĆ; podmiana całości wymaga "
                 "powiadomienia o zmianie właściwości i zdarza się rzadko."
             ),
             expect="Kolekcja musi powiadamiać o zmianie zawartości; podmiana na nową listę wymaga powiadomienia.")
]


def fill() -> None:
    register(_T)

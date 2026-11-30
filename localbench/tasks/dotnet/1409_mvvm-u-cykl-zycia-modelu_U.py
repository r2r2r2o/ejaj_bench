# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-u-cykl-zycia-modelu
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
"""mvvm-u-cykl-zycia-modelu — MVVM: model widoku trzyma dane po zamknięciu ekranu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-u-cykl-zycia-modelu", domain="mvvm", level=6,
             tags=["statyczna"],
             title="MVVM: model widoku trzyma dane po zamknięciu ekranu",
             prompt=(
                 "W aplikacji z przechodzeniem między widokami pamięć rośnie przy każdym "
                 "otwarciu i zamknięciu. Opisz cykl życia obiektu prezentacji i wskaż miejsca, w "
                 "których zwykle powstaje wyciek."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["czas życia", "czas zycia", "utworzen", "zwolnien", "zasięg", "zasieg", "zakres"],
                 ["odpinan", "subskrypcj", "nasłuchiwacz", "nasluchiwacz", "zdarzen", "wyrejestruj", "off"],
                 ["zależnośc", "zaleznos", "usług", "uslug", "dłużej", "dluzej", "statyczn", "globaln", "singleton"],
                 ["widok", "ekran", "referencj", "trzyma", "odwołan", "odwolan", "cykl"],
                 ["zwolnien", "zwalnia", "zakończ", "zakoncz", "anuluj", "przerwij", "posprzątaj", "posprzataj"],
             ]),
             solution=(
                 "Model widoku ma CZAS ŻYCIA powiązany z ekranem: powstaje przy wejściu, "
                 "kończy przy wyjściu. Wyciek bierze się z tego, że coś żyje DŁUŻEJ i TRZYMA "
                 "REFERENCJĘ do niego. Cztery typowe miejsca: (1) SUBSKRYPCJE zdarzeń i "
                 "nasłuchiwacze nie ODPINANE przy zamknięciu; (2) USŁUGI o dłuższym czasie życia "
                 "albo obiekty GLOBALNE, które zapisują referencję do modelu (rejestracja w "
                 "menedżerze, cache); (3) WIDOK trzymany przez model albo przez zależność "
                 "zwrotną — cykl, którego nie widzi zwykłe zwalnianie; (4) zadania w tle, które "
                 "kończą się po zamknięciu i zapisują wynik do porzuconego modelu. Rozwiązanie "
                 "projektowe: jawny ZAKRES (scope) na ekran, wszystkie zależności w nim, "
                 "SPRZĄTANIE w jednym miejscu przy zamykaniu, ANULOWANIE zadań w tle i "
                 "rejestrowanie się tylko przez słabe referencje tam, gdzie to wspierane."
             ),
             expect="""Cykl życia modelu równy ekranowi; wycieki z subskrypcji, usług globalnych, referencji zwrotnych i zadań w tle.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: czas życia, czas zycia, utworzen, zwolnien, zasięg, zasieg, zakres, zwolnien, zwalnia, zakończ, zakoncz, anuluj, przerwij, posprzątaj, posprzataj.""")
]


def fill() -> None:
    register(_T)

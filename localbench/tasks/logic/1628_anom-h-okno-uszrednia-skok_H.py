# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anom-h-okno-uszrednia-skok
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""anom-h-okno-uszrednia-skok — Anomalie: średnia z 15 minut ukrywa 40-sekundową awarię (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-h-okno-uszrednia-skok", domain="anomalie",
             level=4, tags=["edge"],
             title="Anomalie: średnia z 15 minut ukrywa 40-sekundową awarię (H)",
             prompt=(
                 "Monitoring liczy średni czas odpowiedzi za 15-minutowe okno i alarmuje, gdy "
                 "przekroczy 500 ms. Awaria trwała 40 sekund, w tym czasie odpowiedzi trwały po "
                 "30 sekund, ale alert nie zadziałał. Średnia w oknie wyniosła 380 ms. Jak to "
                 "możliwe i co zmienić w metryce, żeby taki incydent wychwycić?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["żądań", "zadan", "request", "próbek", "probek"],
                 ["średnia", "srednia", "uśrednia", "usrednia"],
                 ["krótk", "krotk", "max", "szczyt"],
                 ["przekrocze", "powyżej", "powyzej", "liczb", "odsetek"],
             ]),
             solution=("Średnia jest ważona liczbą ukończonych żądań, nie samym czasem awarii. "
                       "Bez liczby żądań w obu okresach nie znamy przyczyny; mały udział wolnych "
                       "żądań może rozcieńczyć skok. Przykład: 9 żądań po 30000 ms i 1481 po "
                       "200 ms daje średnią 380 ms. Przy równym ruchu przez 40 s i 860 s "
                       "średnia wyniosłaby około 1524 ms, czyli ponad próg. Sprawdź też okna "
                       "ukończeń i żądania jeszcze niezakończone. Monitoruj liczbę i odsetek "
                       "przekroczeń w krótkich oknach, ewentualnie max z polityką szumu. "
                       "Percentyle p95 i p99 pomagają, ale rzadkie zdarzenia mogą nie zmienić obu."),
             expect="Średnia zależy od liczby żądań i okna ukończeń; monitoruj liczbę przekroczeń lub max w krótkich oknach. Percentyle mogą przeoczyć rzadkie zdarzenia.")
]


def fill() -> None:
    register(_T)

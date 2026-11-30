# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=sqlite-pulapka-persystencja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""sqlite-pulapka-persystencja — SQLite: pułapka `:memory:` i WAL w aplikacji webowej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="sqlite-pulapka-persystencja", domain="sqlite", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="SQLite: pułapka `:memory:` i WAL w aplikacji webowej",
             prompt=("Aplikacja otwiera ulotną bazę, która żyje tylko w obrębie procesu, i robi to "
                     "przy każdym żądaniu. Dane znikają między żądaniami. Wyjaśnij mechanizm, który "
                     "to powoduje, podaj poprawkę zapewniającą trwałość i wskaż, kiedy warto "
                     "przełączyć się na dziennik zapisu wyprzedzającego. Nazwij ten tryb dziennika."),
             max_tokens=550,
             evaluator=must_have([
                 [["memory", ":memory:", "pamiec", "pamięc"]],
                 [["nowe polaczenie", "nowe połączenie", "kazde polaczenie", "każde połączenie",
                   "per connection", "osobn"]],
                 [["app.db", "sqlite.db", "na dysku", "plik bazy", "plikow"]],
                 [["wal", "journal", "wspolbieznosc", "współbieżność", "zapis"]],
             ]),
             expect="`:memory:` jest osobną bazą na połączenie. Dla trwałości użyj pliku app.db. "
                    "Współdzielona baza pamięciowa istnieje do zamknięcia ostatniego połączenia "
                    "w tym samym procesie, nie jest trwała. WAL wspiera równoległy odczyt i zapis.",
             solution=":memory: to osobna baza dla każdego połączenia i znika po jego zamknięciu. "
                      "Dla trwałości użyj pliku bazy app.db. URI file::memory:?cache=shared "
                      "pozwala współdzielić bazę w jednym procesie tylko dopóki przynajmniej jedno "
                      "połączenie pozostaje otwarte; to nie jest trwałość. WAL "
                      "(PRAGMA journal_mode=WAL) umożliwia współbieżny odczyt i zapis.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-h-kolumna-not-null-w-migracji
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ef-h-kolumna-not-null-w-migracji — EF Core: migracja nowej kolumny wywala się na istniejących wierszach (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-h-kolumna-not-null-w-migracji", domain="entityframework",
             level=4, tags=["edge", "statyczna"],
             title="EF Core: migracja nowej kolumny wywala się na istniejących wierszach (H)",
             prompt=(
                 "Do encji dodano pole `string Kod` (wymagane, NOT NULL) i wygenerowano migrację. "
                 "Na pustej bazie testowej migracja przechodzi, na produkcyjnej kończy się "
                 "błędem o wartości NULL. Zespół chce dodać `Nullable = true`. Wyjaśnij "
                 "przyczynę i podaj lepsze rozwiązanie."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["istniejąc", "istniejac", "wiersze", "rekord"],
                 ["wartość domyśln", "wartosc domysln", "default", "domyśln", "domysln"],
                 ["trzy etap", "trzech etap", "etapami", "kilku migracj", "kilku kroków",
                  "kilku krokow"],
                 ["backfill", "uzupełnij dane", "uzupelnij dane", "wypełnij", "wypelnij"],
                 ["nullable", "null", "dopuszcz", "przechodni", "przejściow", "przejsciow"],
             ]),
             solution=(
                 "Migracja dodaje kolumnę DO TABELI Z DANYMI: każdy ISTNIEJĄCY wiersz dostaje "
                 "pustą wartość, a ograniczenie NOT NULL nie pozwala jej zapisać — stąd błąd. Na "
                 "pustej bazie problemu nie ma, bo nie ma wierszy. `Nullable = true` to "
                 "obejście, które psuje model: pole jest wymagane w logice, a baza pozwala na "
                 "NULL, więc nie sprawdzi tego, co miała sprawdzać. Właściwe podejście "
                 "przechodzi przez TRZY ETAPY (wzorzec zmian kompatybilnych): (1) dodać kolumnę "
                 "jako NULL-owalną, (2) wykonać BACKFILL — uzupełnić dane sensowną WARTOŚCIĄ "
                 "DOMYŚLNĄ albo wyliczoną (w migracji SQL albo osobnym skrypcie, partiami, "
                 "żeby nie zamknąć tabeli), (3) dopiero potem zmienić kolumnę na NOT NULL. "
                 "Alternatywa dla nowych kolumn: `DEFAULT` w definicji (wtedy baza wypełni "
                 "istniejące wiersze w jednej operacji) — ale uwaga, w niektórych bazach "
                 "dodanie DEFAULT z NOT NULL nadal przepisuje tabelę, więc trzeba to sprawdzić. "
                 "Zasada: migracja musi być PRZEJŚCIOWO zgodna z danymi, które już są; model "
                 "docelowy ustala się na końcu, a nie od razu."
             ),
             expect="Istniejące wiersze dostają NULL; potrzebny default/backfill i trzy etapy, "
                    "nie Nullable na stałe.")
]


def fill() -> None:
    register(_T)

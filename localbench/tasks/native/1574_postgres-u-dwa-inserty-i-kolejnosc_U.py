# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=postgres-u-dwa-inserty-i-kolejnosc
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
"""postgres-u-dwa-inserty-i-kolejnosc — PostgreSQL: dwa inserty i numer, który nie istnieje (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-u-dwa-inserty-i-kolejnosc", domain="postgres",
             level=6,
             title="PostgreSQL: dwa inserty i numer, który nie istnieje (U)",
             prompt=(
                 "Dwie transakcje wstawiają wiersze do tabeli z kolumną `id GENERATED ALWAYS AS "
                 "IDENTITY` i wycofują się jedna po drugiej. W tabeli zostaje luka w numeracji: "
                 "identyfikatory 2 nie ma, choć nikt go nie usunął. Do tego przy dużym ruchu "
                 "jedna transakcja zablokowała się na wstawianiu. Wyjaśnij oba zjawiska."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["sekwencj", "sekwencji", "sekwencja", "sequence", "licznik"],
                 ["nie jest transakcyjn", "nie jest transakcyjna", "poza transakcj", "poza transakcja",
                  "nie wycof", "nie cofa"],
                 ["luk", "dziur", "przerw w numeracj"],
                 ["rolback", "rollback", "wycofani", "wycofa", "rollbacku"],
                 ["blokad", "lock", "zamek", "zamki", "zamka"],
             ]),
             solution=(
                 "Oba zjawiska wynikają z tego samego: wartości `IDENTITY` pochodzą z SEKWENCJI, "
                 "a sekwencja jest celowo NIE TRANSAKCYJNA. `nextval` zwiększa LICZNIK i "
                 "natychmiast zwraca wartość, nie czekając na COMMIT i nie wycofując się przy "
                 "ROLLBACK — dzięki temu dwie transakcje nie muszą się blokować, żeby dostać "
                 "unikalne numery. Skutek: wycofany wstawiony wiersz zostawia DZIURĘ w "
                 "numeracji (id 2 nigdy nie wróci), a luki powstają też przy błędach, przy "
                 "PRZERWANIU sesji i przy współdzielonych cache’ach. To NIE błąd i nie wolno na "
                 "identyfikatorach opierać logiki typu „liczba wierszy = max id”. Drugie "
                 "zjawisko: sekwencje w PostgreSQL są pobierane z pamięci podręcznej, ale "
                 "BLOKADA przy wstawianiu to zwykle nie sama sekwencja, a UNIKALNY indeks lub "
                 "zamek na wierszu/stronie: przy kolidujących kluczach (np. wymuszony "
                 "identyfikator) jedna transakcja czeka na zakończenie drugiej (LOCK), a przy "
                 "wstawianiu do tego samego indeksu dochodzi do rywalizacji o strony. Poprawki: "
                 "zwiększyć `CACHE` sekwencji, użyć `BIGINT` (int się kończy), nie wymuszać "
                 "identyfikatorów z aplikacji (`OVERRIDING SYSTEM VALUE` tylko celowo), a do "
                 "numeracji ciągłej — jeśli naprawdę potrzebna — użyć osobnego mechanizmu z "
                 "blokadą, ale z pełną świadomością, że to z definicji wąskie gardło."
             ),
             expect="Sekwencja nie jest transakcyjna: rollback zostawia lukę. Blokady przy "
                    "wstawianiu to indeks/wiersze, nie sama sekwencja.")
]


def fill() -> None:
    register(_T)

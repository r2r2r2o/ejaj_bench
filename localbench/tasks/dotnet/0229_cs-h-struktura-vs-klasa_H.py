# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-h-struktura-vs-klasa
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
"""cs-h-struktura-vs-klasa — C#: struktura kopiuje przy przypisaniu (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-h-struktura-vs-klasa", domain="csharp", level=4, tags=["edge", "statyczna"],
             title="C#: struktura kopiuje przy przypisaniu (hard)",
             prompt=(
                 "Zmiana pola w strukturze przekazanej do metody nie działa na oryginale, a ta sama "
                 "operacja na klasie działa. Wyjaśnij, dlaczego."
             ),
             max_tokens=500,
             # F0514: prompt pyta DLACZEGO — dwie pary semantyczne (kopia całej
             # wartości vs kopia samej referencji). Fixy (ref/out) i boxing
             # niezamawiane, wypadają z punktacji.
             evaluator=must_have([
                 ['kopia całej', 'kopii całej', 'kopia calej', 'kopiuje całą',
                  'kopiuje cala', 'kopiowana jest cała', 'kopiowana jest cala',
                  'powstaje kopia', 'kopię struktury', 'kopie struktury', 'kopię wartości',
                  'kopia wartości', 'kopiowana jest wartość', 'kopia danych'],
                 ['kopia referencji', 'kopii referencji', 'kopiowana jest referencja',
                  'kopiowana jest tylko referencja', 'tylko referencja', 'ten sam obiekt',
                  'referencja na ten sam', 'kopię referencji', 'kopię odwołania',
                  'kopia odwołania', 'kopię wskaźnika'],
                 ['typ wartościowy', 'typ wartosciowy', 'value type',
                  'typem wartościowym', 'typem wartosciowym'],
                 ['typ referencyjny', 'typem referencyjnym'],
             ]),
             solution='Struktura jest typem wartościowym (value type): przy przypisaniu i przekazaniu do metody powstaje KOPIA CAŁEJ struktury, więc modyfikacja działa na kopii, nie na oryginale. Klasa to typ referencyjny — kopiowana jest TYLKO REFERENCJA na ten sam obiekt, więc zmiana jest widoczna. (Poprawki jak `ref`/`out` czy zwrot nowej wartości to osobny temat, niepytany.)',
             expect="Struct kopiuje się przy przekazaniu (typ wartościowy) — powstaje kopia wartości; klasa przekazuje kopię referencji (ten sam obiekt), użyj ref/out albo zwróć nowy. Typ referencyjny ≠ typ wartościowy.")
]


def fill() -> None:
    register(_T)

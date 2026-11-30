# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-u-struktura-kopia
# verifier_kind=consistency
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""vb-u-struktura-kopia — VB.NET: struktura przekazana do metody

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-struktura-kopia", domain="vbnet", tags=["statyczna"], level=6,
             title="VB.NET: struktura przekazana do metody",
             prompt=(
                 "Struktura z polem publicznym jest przekazywana do metody, a zmiana pola w metodzie "
                 "nie jest widoczna na zewnątrz. Wyjaśnij i podaj dwie poprawki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["typ wartościow", "value type", "kopiowan"],
                 ["byval", "kopia"],
                 ["byref", "referencj"],
                 ["immutable", "niemutowaln"],
                 ["klasa", "typ referencyjn"],
                 ["boxing", "opakowan", "konwersj"],
             ]),
             solution='Struktura jest TYPEM WARTOŚCIOWYM (VALUE TYPE), więc domyślne `ByVal` przekazuje KOPIĘ — metoda modyfikuje własną kopię, a oryginał zostaje bez zmian. Poprawka pierwsza (najprostsza): `ByRef`, wtedy metoda dostaje REFERENCJĘ do oryginału. Poprawka druga (lepsza projektowo): uczynić strukturę NIEMUTOWALNĄ (immutable) i zwracać nową wartość z metody, a przy potrzebie współdzielenia stanu użyć KLASY (typ referencyjny). Osobna pułapka: struktura w kolekcji niebędącej tablicą ulega BOXINGOWI, więc modyfikacja przez interfejs działa na opakowaniu.',
             expect="ByVal kopiuje strukturę; ByRef albo niemutowalna struktura lub klasa.")
]


def fill() -> None:
    register(_T)

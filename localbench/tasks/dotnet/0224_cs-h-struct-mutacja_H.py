# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-h-struct-mutacja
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
"""cs-h-struct-mutacja — C#: mutacja struktury w kolekcji (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-h-struct-mutacja", domain="csharp", level=4, tags=["edge", "statyczna"],
             title="C#: mutacja struktury w kolekcji (hard)",
             prompt=(
                 "`Point` to mutowalna struktura z polami X/Y. `var list = new "
                 "List<Point> { new Point(1, 2) }; var p = list[0]; p.X = 5;` — "
                 "kompilator pozwala, ale zmiana NIE jest widoczna w liście.\n"
                 "a) Dlaczego?\n"
                 "b) Jak poprawnie zmienić element?\n"
                 "c) Czym różni się to zachowanie dla `class`?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["wartoś", "value type", "kopia", "kopiowan"],
                 ["indeks", "list[0] =", "przypisa", "podstaw"],
                 ["referencj", "class", "wskaźnik", "wskaznik"],
                 ["niemutowaln", "readonly", "record struct", "pulapka", "pułapka"],
             ]),
             solution=(
                 'a) `Point` to struktura (value type): `list[0]` zwraca KOPIĘ, więc '
                 '`p.X = 5` zmienia kopię, nie element w liście.\n'
                 'b) Poprawnie: `list[0] = new Point(5, p.Y)` albo — w C# 10+ — przez '
                 '`CollectionsMarshal.AsSpan(list)[0].X = 5` (mutacja w miejscu) albo '
                 'użyć `record struct` z `with`.\n'
                 'c) Dla `class` (typ referencyjny) `list[0]` zwraca referencję do tego '
                 'samego obiektu, więc mutacja byłaby widoczna — stąd cała pułapka: '
                 'ta sama składnia, inne zachowanie.'
             ),
             expect="""Struktura kopiowana; list[0] = nowa wartość; dla class działa inaczej.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: niemutowaln, readonly, record struct, pulapka, pułapka.""")
]


def fill() -> None:
    register(_T)

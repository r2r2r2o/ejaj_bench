# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-h-obciecie-obiektu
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""cpp-h-obciecie-obiektu — C++: obiekt obcięty przy przekazaniu przez wartość (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-h-obciecie-obiektu", domain="cpp",
             level=4, tags=["edge"],
             title="C++: obiekt obcięty przy przekazaniu przez wartość (H)",
             prompt=(
                 "Klasa `Figura` ma wirtualną metodę `pole()` i wirtualny destruktor. Funkcja "
                 "`void pokaz(Figura f)` dostaje `Kwadrat`, ale wypisuje pole figury bazowej. "
                 "Wersja z `void pokaz(Figura& f)` działa poprawnie. Wyjaśnij mechanizm "
                 "i powiedz, co się dzieje z destruktorem."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["obciec", "obcięci", "obcieci", "slicing", "kopia", "kopię", "kopie"],
                 ["typ statyczny", "typu statycznego", "statyczny typ", "Figura", "części bazowej",
                  "czesci bazowej"],
                 ["dynamiczn", "polimorfiz", "tablic", "vtable"],
                 ["referencj", "wskaźnik", "wskaznik"],
                 ["destruktor", "zniszcz"],
             ]),
             solution=(
                 "To klasyczne OBCIĘCIE OBIEKTU (object slicing). Parametr `Figura f` jest "
                 "przekazywany przez wartość, więc kompilator tworzy NOWY obiekt typu "
                 "statycznego `Figura` — z części bazowej — i kopiuje do niego tylko składowe "
                 "bazy. Część pochodna (pola `Kwadrat`) nie ma gdzie się zmieścić i znika. "
                 "Wywołanie `f.pole()` idzie przez vtable kopii — kopia MA TYP DYNAMICZNY "
                 "`Figura`, więc POLIMORFIZM działa poprawnie, tyle że na obciętym obiekcie: "
                 "wykonuje się wersja z bazy, bo DYNAMICZNY typ to `Figura` (a typ STATYCZNY "
                 "parametru też). To nie jest błąd kompilatora, tylko skutek kopiowania przez "
                 "wartość: polimorfizm wymaga pośrednictwa. Rozwiązanie: przekazać przez "
                 "REFERENCJĘ (`Figura&`) albo WSKAŹNIK, wtedy żadna kopia nie powstaje i vtable "
                 "pozostaje ten sam. Z DESTRUKTOREM: powstały dwa ODRĘBNE obiekty — kopia typu "
                 "`Figura` jest ZNISZCZONA swoim (wirtualnym, ale bazowym) destruktorem, "
                 "a ORYGINAŁ (`Kwadrat` wołającego) zostanie zniszczony osobno, własnym "
                 "destruktorem, gdy skończy się jego życie. To także powód, dla którego "
                 "nie wolno trzymać polimorficznych obiektów w kontenerze `std::vector<Figura>` — "
                 "trzeba `std::vector<std::unique_ptr<Figura>>`."
             ),
             expect="""Obcięcie: kopia typu bazowego, brak vtable, destruktor pochodny się nie woła; przekazać przez referencję.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: typ statyczny, typu statycznego, statyczny typ, Figura, części bazowej, czesci bazowej.""")
]


def fill() -> None:
    register(_T)

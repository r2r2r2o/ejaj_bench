# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-h-byval-byref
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
"""vb-h-byval-byref — VB.NET: ByVal a ByRef dla typów referencyjnych (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-byval-byref", domain="vbnet", level=4, tags=["edge", "statyczna"],
             title="VB.NET: ByVal a ByRef dla typów referencyjnych (hard)",
             prompt=(
                 "`Sub Zmien(ByVal s As String) : s = \"nowy\" : End Sub` — po wywołaniu "
                 "zmienna w miejscu wywołania NIE zmieniła się.\n"
                 "a) Dlaczego, skoro String to klasa?\n"
                 "b) Co by się stało z `List` przekazaną ByVal?\n"
                 "c) Kiedy potrzebny jest ByRef?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["niemutowaln", "niezmienn", "immutable", "nowy obiekt"],
                 # B.2s: litera (b) wymaga powiedzenia, że ByVal dla `List` kopiuje
                 # REFERENCJĘ do tego samego obiektu, więc DODANIE elementu jest widoczne
                 # (a samo przypisanie — nie). Odpowiedź 20261112-123120 napisała
                 # „lista zostanie SKOPIOWANA, a nie odwołana… nie wpłyną na oryginalną
                 # listę" — zdanie prawdziwe dla przypisania, ale grupę 1 (mechanizm)
                 # i grupę 2 (mutacja) traktuje zamiennie. Nie dodajemy tu „skopiowan"/
                 # „kopia", bo to wzmacnia właśnie ów błąd.
                 ["referencj", "kopia referencji", "ta sama referencja", "ten sam obiekt"],
                 # B.2s: grupa 2 („mutacja jest widoczna"). Samo „zmieni" trafiało
                 # w zdanie o przypisaniu („przypisanie zmienia tylko lokalną kopię")
                 # i w „zmiana będzie widoczna" z litery (c) — czyli w treść o ByRef,
                 # nie o mutacji przez ByVal. Wymagamy słów o MUTACJI.
                 ["dodanie", "dodajac", "dodając", "dodamy", "modyfikacj", "mutacj",
                  "mutujemy", "element do listy"],
                 ["przypisa", "podstawi", "zmieni referencj"],
             ]),
             solution=(
                 'a) `ByVal` kopiuje REFERENCJĘ, ale `String` jest niemutowalny — '
                 'przypisanie `s = "nowy"` tworzy NOWY obiekt i zmienia tylko lokalną '
                 'kopię referencji.\n'
                 'b) `List` przekazana ByVal, gdybyśmy DODALI element, zmieniłaby się u '
                 'wywołującego — bo mutujemy ten sam obiekt (referencja ta sama).\n'
                 'c) `ByRef` jest potrzebny, gdy chcemy ZMIENIĆ samą referencję '
                 '(podstawić inny obiekt) widocznie u wywołującego.'
             ),
             expect="String niemutowalny; ByVal kopiuje referencję; mutacja widoczna, przypisanie nie.")
]


def fill() -> None:
    register(_T)

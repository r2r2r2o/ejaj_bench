# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-h-konflikt-wersji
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""nuget-h-konflikt-wersji — NuGet: dwie biblioteki żądają niezgodnych wersji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-h-konflikt-wersji", domain="nuget", level=4,
             tags=["edge", "statyczna"],
             title="NuGet: dwie biblioteki żądają niezgodnych wersji",
             prompt=(
                 "Po dodaniu pakietu przywracanie kończy się konfliktem wersji: dwie zależności "
                 "wymagają różnych, niezgodnych zakresów tej samej biblioteki. Wyjaśnij, jak "
                 "rozwiązywane są wersje, i jak rozwiązać konflikt."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przedział", "przedzial", "minimum", "doln", "górn", "gorn", "wide", "widełk"],
                 ["najwyższ", "najwyzsz", "najbliższ", "najblizsz", "najniższ", "najnizsz", "wybór", "wybor"],
                 ["drzew", "graf", "pośredn", "posredn", "przechodn", "tranzytywn"],
                 ["podnieś", "podnies", "podniesien", "aktualizacj", "nadpisan", "wymuś", "wymus", "bezpośredn"],
             ]),
             solution=(
                 "Zależności deklaruje się ZAKRESAMI, a nie jedną wersją; narzędzie buduje GRAF "
                 "zależności bezpośrednich i PRZECHODNICH i szuka wersji spełniającej wszystkie "
                 "ZAKRESY naraz — zwykle bierze NAJNIŻSZĄ dopuszczalną, a przy konflikcie "
                 "podnosi. Konflikt oznacza, że PRZEDZIAŁY się nie przecinają: jedna biblioteka "
                 "wymaga starszej wersji niż dolna granica drugiej. Rozwiązania: (1) PODNIEŚĆ "
                 "bezpośrednią zależność do wersji zgodnej z oboma (najczęstsze i najlepsze); (2) "
                 "zaktualizować pakiet, który ciągnie starą wersję; (3) WYMUSIĆ wersję jawnym "
                 "nadpisaniem — ale to ryzykowne, bo może złamać bibliotekę wymagającą starszej; "
                 "(4) jeśli to możliwe, usunąć jedną z kolidujących zależności. Warto czytać "
                 "drzewo zależności, bo winowajca bywa głęboko, nie w pliku projektu."
             ),
             expect="Zakresy i graf zależności przechodnich; podnieść bezpośrednią zależność, nadpisanie jako ostateczność.")
]


def fill() -> None:
    register(_T)

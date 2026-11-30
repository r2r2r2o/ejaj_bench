# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-v-wersjonowanie-semantyczne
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
"""nuget-v-wersjonowanie-semantyczne — NuGet: aktualizacja poprawkowa zepsuła aplikację

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-v-wersjonowanie-semantyczne", domain="nuget", level=5,
             tags=["statyczna"],
             title="NuGet: aktualizacja poprawkowa zepsuła aplikację",
             prompt=(
                 "Biblioteka podniosła numer wersji łatki, a po aktualizacji aplikacja przestała "
                 "działać. Wyjaśnij, jakie znaczenie mają numery wersji i jak deklarować "
                 "zależności, żeby taki przypadek ograniczyć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["numer", "trzy", "częśc", "czesc", "major", "minor", "patch", "główn", "glown"],
                 ["kompatybiln", "zgodn", "wstecz", "złaman", "zlaman", "breaking", "zmian"],
                 ["zakres", "przedział", "przedzial", "doln", "górn", "gorn", "wide", "od-do"],
                 ["blokad", "lock", "przypięt", "przypiet", "dokładn", "dokladn", "pin"],
             ]),
             solution=(
                 "Numer wersji ma trzy CZĘŚCI: GŁÓWNĄ (zmiany niekompatybilne), pośrednią "
                 "(nowe funkcje zgodne wstecz) i łatkę (poprawki). Zgodnie z tą umową zmiana "
                 "łatki nie powinna niczego psuć — ale umowa jest tylko konwencją, a autorzy "
                 "bibliotek łamią ją, publikując złamaną zmianę pod numerem łatki. Dlatego: (1) "
                 "deklarować ZAKRESY dopuszczające aktualizacje, ale nie wszystko: od wersji do "
                 "kolejnej głównej; (2) w aplikacjach produkcyjnych stosować BLOKADĘ (plik "
                 "przypiętych wersji), żeby wdrożenie nie zmieniło zależności po cichu; (3) "
                 "aktualizować świadomie, z testami, a nie automatycznie w tle; (4) czytać "
                 "informacje o zmianach, bo numer nie zastąpi wiedzy. Wniosek: wersjonowanie "
                 "semantyczne pomaga, ale nie zwalnia z testów."
             ),
             expect="Trzy części numeru i umowa zgodności; zakresy plus blokada wersji i świadome aktualizacje z testami.")
]


def fill() -> None:
    register(_T)

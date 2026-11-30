# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-v-pulapka-flavor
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
"""androidsdk-v-pulapka-flavor — Android SDK: wariant produktu miesza zasoby

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-pulapka-flavor", domain="androidsdk", level=5,
             tags=["statyczna"],
             title="Android SDK: wariant produktu miesza zasoby",
             prompt=(
                 "Dwa warianty produktu mają różne pliki konfiguracyjne, ale po zbudowaniu oba "
                 "zawierają ten sam. Wyjaśnij, jak działa rozstrzyganie zasobów i jak wymusić "
                 "poprawny zestaw."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["katalog", "folder", "src", "zestaw źródł", "zestaw zrodl"],
                 ["priorytet", "pierwszeństw", "pierwszenstw", "kolejność", "kolejnosc"],
                 ["merg", "scal", "łączen", "laczen", "nadpis"],
                 ["buildtype", "wariant", "flavor", "produkt"],
                 ["czyszczen", "clean", "rebuild", "cache", "przebudow"],
             ]),
             solution=(
                 "Zasoby są rozstrzygane po KATALOGACH źródłowych — każdy wariant ma własny "
                 "katalog (src/<flavor>/res) i obowiązuje PRIORYTET: wariant produktu bije główny "
                 "zestaw, a wynik jest MERGOWANY. Ten sam plik w dwóch miejscach nie powoduje "
                 "błędu — wygrywa wyższy priorytet, więc identyczna nazwa w zestawie głównym może "
                 "przesłonić wariant, jeśli ścieżka lub nazwa się nie zgadzają. Gdy obraz jest "
                 "nieaktualny, pomaga CZYSZCZENIE i przebudowa bez CACHE."
             ),
             expect="Katalogi per wariant, priorytet i merging; clean/rebuild przy cache.")
]


def fill() -> None:
    register(_T)

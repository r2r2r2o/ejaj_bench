# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-v-rozmiar-apk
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
"""androidsdk-v-rozmiar-apk — Android SDK: aplikacja waży za dużo

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-rozmiar-apk", domain="androidsdk", level=5,
             tags=["statyczna"],
             title="Android SDK: aplikacja waży za dużo",
             prompt=(
                 "Plik instalacyjny urósł do 120 MB i sklep ostrzega. Opisz, jak zdiagnozować, "
                 "co go wypełnia, i jak zmniejszyć rozmiar bez utraty funkcji."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["analiz", "analyzer", "raport rozmiar", "apk analyzer", "inspekcj"],
                 ["app bundle", "aab", "split", "podział", "podzial", "dynamiczn"],
                 ["shrinker", "r8", "proguard", "minify", "obfuskacj"],
                 ["zasob", "resource", "nieużywan", "nieuzywan", "obraz", "webp"],
                 ["abi", "architektur", "ndk", "bibliotek", "natywn"],
             ]),
             solution=(
                 "Najpierw DIAGNOZA: APK ANALYZER pokazuje, co zajmuje miejsce — kod, zasoby, "
                 "biblioteki natywne. Redukcja: (1) publikować w formacie APP BUNDLE z PODZIAŁEM, "
                 "żeby użytkownik pobierał tylko potrzebne części (w tym ABI); (2) włączyć SHRINKER "
                 "R8 (MINIFY) — usuwa nieużyty kod i zasoby; (3) odchudzić ZASOBY: usunąć "
                 "NIEUŻYWANE, kompresować obrazy (WebP), ograniczyć gęstości; (4) sprawdzić "
                 "BIBLIOTEKI NATYWNE dla niepotrzebnych ARCHITEKTUR."
             ),
             expect="APK Analyzer, App Bundle ze splitami, R8, zasoby i ABI.")
]


def fill() -> None:
    register(_T)

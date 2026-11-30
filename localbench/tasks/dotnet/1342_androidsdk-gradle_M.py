# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-gradle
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
"""androidsdk-gradle — Android SDK: Gradle — warianty i flavor'y

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-gradle", domain="androidsdk", kind="text", level=3,
             tags=["statyczna"],
             title="Android SDK: Gradle — warianty i flavor'y",
             prompt=("W Gradle dla Androida: jak zdefiniować dwa warianty produktu (prod/dev) "
                     "z różnymi adresami API i osobnymi identyfikatorami aplikacji? Jak wstawić "
                     "stałą tylko do jednego wariantu? Wyjaśnij też różnicę między typem budowania "
                     "a wariantem produktu oraz co robi włączanie zaciemniania kodu."),
             max_tokens=1800,
             evaluator=must_have([
                 [["flavor", "productflavors", "smak"]],
                 [["buildtype", "buildtypes", "debug", "release"]],
                 [["applicationid", "suffix"]],
                 [["buildconfigfield", "resvalue", "manifestplaceholder", "placeholder"]],
                 [["minify", "proguard", "r8"]],
             ]),
             expect="productFlavors { dev { applicationIdSuffix '.dev' } prod { ... } } plus "
                    "buildConfigField/resValue/manifestPlaceholders dla adresów API. buildTypes: "
                    "debug (niezminifikowany) i release (minifyEnabled true + proguard/r8). "
                    "Wariant = flavor × buildType (np. devDebug).",
             solution="productFlavors: dev (applicationIdSuffix \".dev\") i prod; adres API przez "
                      "buildConfigField/resValue. buildTypes: debug i release z minifyEnabled true "
                      "(R8/ProGuard). Warianty to kombinacje, np. devDebug, prodRelease.")
]


def fill() -> None:
    register(_T)

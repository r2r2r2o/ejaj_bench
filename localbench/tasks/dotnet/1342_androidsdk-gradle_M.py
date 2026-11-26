"""androidsdk-gradle — Android SDK: Gradle — warianty i flavor'y

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-gradle", domain="androidsdk", kind="text", difficulty=3,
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

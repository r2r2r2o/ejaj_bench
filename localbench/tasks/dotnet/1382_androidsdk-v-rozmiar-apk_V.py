"""androidsdk-v-rozmiar-apk — Android SDK: aplikacja waży za dużo

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-rozmiar-apk", domain="androidsdk", difficulty=4,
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

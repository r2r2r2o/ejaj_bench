"""yaml-v-tag-niestandardowy — YAML: własne tagi typów (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-tag-niestandardowy", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: własne tagi typów (very hard)",
             prompt=(
                 "Plik zawiera `!include` i `!!binary` obok zwykłych wartości. Wyjaśnij, jak to "
                 "czytać i na co uważać przy bezpieczeństwie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["tag", "tagi", "typ", "konstruktor"],
                 ["bezpieczn", "safe_load", "unsafe", "wykonania kodu", "kod"],
                 ["nieznan", "nieznany tag", "nieobsługiw", "nieobslugiw", "błąd", "blad"],
                 ["rozszerz", "rozszerzenia", "niestandard", "własn", "wlasn", "include"],
                 ["binary", "base64", "zdekodowan", "dekodowan", "bajt"],
             ]),
             solution=(
                 "`!!binary` to standardowy TAG typu — wartość jest w base64 i należy ją "
                 "ZDEKODOWAĆ. `!include` to tag NIESTANDARDOWY (rozszerzenie konkretnego narzędzia, "
                 "np. Ansible), a nie część specyfikacji YAML — zwykły parser zgłosi BŁĄD "
                 "nieznanego tagu. Bezpieczeństwo: wczytuj przez `safe_load`, bo parsery "
                 "obsługujące dowolne TAGI potrafią skonstruować obiekt i doprowadzić do WYKONANIA "
                 "KODU; nieznane tagi trzeba jawnie zarejestrować, a nie wyłączać walidację."
             ),
             expect="!!binary = base64 do dekodowania, !include jest niestandardowy; safe_load, nie wykonuj tagów.")
]


def fill() -> None:
    register(_T)

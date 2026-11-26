"""android-v-pulapka-kontekst — Android: wyciek kontekstu przez długo żyjący obiekt

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-pulapka-kontekst", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: wyciek kontekstu przez długo żyjący obiekt",
             prompt=(
                 "Singleton trzyma referencję do kontekstu i po kilkudziesięciu obrotach ekranu "
                 "pamięć rośnie. Wyjaśnij mechanizm i podaj poprawny kontekst do użycia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wyciek", "leak", "nie zwaln", "trzyma referencj"],
                 ["activity", "kontekst activity", "activity context"],
                 ["aplikacj", "application context", "getapplicationcontext"],
                 ["cykl", "lifecycle", "dłużej niż", "dluzej niz", "przeżywa"],
                 # „obrócenie" to ta sama czynność co „obrót" — bez tego wariantu
                 # poprawny wzorzec dostawał 0,80 (kara za odmianę słowa)
                 ["obrót", "obrot", "obróceni", "obroceni", "rekreacj", "recreate"],
             ]),
             solution=(
                 "Singleton żyje DŁUŻEJ niż Activity, więc trzymając jej kontekst, utrzymuje całą "
                 "Activity w pamięci — to WYCIEK: każde obrócenie zostawia kolejną instancję, bo "
                 "wcześniejsza nie może zostać zwolniona. Poprawnie: do obiektów o długim cyklu "
                 "życia używać KONTEKSTU APLIKACJI (getApplicationContext), który jest jeden i "
                 "żyje tyle, co proces. Kontekst ACTIVITY wolno trzymać tylko w obiektach o "
                 "równie krótkim cyklu życia."
             ),
             expect="Singleton trzyma Activity; użyć application context.")
]


def fill() -> None:
    register(_T)

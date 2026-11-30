# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-v-pulapka-kontekst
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
"""android-v-pulapka-kontekst — Android: wyciek kontekstu przez długo żyjący obiekt

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-pulapka-kontekst", domain="android", level=5,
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
             expect="""Singleton trzyma Activity; użyć application context.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wyciek, leak, nie zwaln, trzyma referencj, cykl, lifecycle, dłużej niż, dluzej niz, przeżywa, obrót, obrot, obróceni, obroceni, rekreacj, recreate.""")
]


def fill() -> None:
    register(_T)

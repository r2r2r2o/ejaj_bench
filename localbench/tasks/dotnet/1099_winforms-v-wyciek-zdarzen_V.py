# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-v-wyciek-zdarzen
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
"""winforms-v-wyciek-zdarzen — WinForms: wyciek przez subskrypcje zdarzeń

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-wyciek-zdarzen", domain="winforms", tags=["statyczna"], level=5,
             title="WinForms: wyciek przez subskrypcje zdarzeń",
             prompt=(
                 "Formularz otwierany wielokrotnie zużywa coraz więcej pamięci. Podejrzewasz "
                 "zdarzenia. Wyjaśnij mechanizm i sposób weryfikacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["subskrypcj", "subskryb", "addhandler"],
                 ["odsubskrybow", "unsubscribe", "usun"],
                 ["siln", "strong reference", "trzyma referencj"],
                 ["garbage", "gc", "nie zwolni"],
             ]),
             solution='Delegat trzyma SILNĄ REFERENCJĘ do obiektu docelowego. Jeśli źródło zdarzenia żyje dłużej niż subskrybent (np. klasa statyczna albo długo żyjący serwis), to SUBSKRYPCJA trzyma zamknięty formularz w pamięci i GARBAGE COLLECTOR go NIE ZWOLNI. Stąd wzrost pamięci przy każdym otwarciu. Weryfikacja: licznik instancji albo profil pamięci po kilkunastu cyklach otwórz/zamknij. Poprawka: ODSUBSKRYBOWAĆ w `FormClosed`/`Dispose` albo użyć słabych referencji (WeakEventManager) tam, gdzie źródło jest długowieczne.',
             expect="""Silna referencja w delegacie; odsubskrybować w Dispose/FormClosed.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: garbage, gc, nie zwolni.""")
]


def fill() -> None:
    register(_T)

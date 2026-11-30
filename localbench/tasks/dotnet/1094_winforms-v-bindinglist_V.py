# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-v-bindinglist
# verifier_kind=consistency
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
"""winforms-v-bindinglist — WinForms: BindingList i powiadomienia o zmianie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-bindinglist", domain="winforms", tags=["statyczna"], level=5,
             title="WinForms: BindingList i powiadomienia o zmianie",
             prompt=(
                 "`DataGridView` podpięty do `List<T>` nie odświeża się po dodaniu elementu. "
                 "Wyjaśnij przyczynę i podaj dwa rozwiązania o różnym zakresie zmian."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["list<t>", "lista nie", "brak powiadomień", "nie zgłasza"],
                 ["ibindinglist", "bindinglist"],
                 ["resetbindings", "currencymanager.refresh"],
             ]),
             solution=("List<T> nie zgłasza ListChanged po dodaniu wiersza. Mała zmiana: "
                       "użyj BindingSource i po zmianie wywołaj BindingSource.ResetBindings(false), "
                       "ewentualnie CurrencyManager.Refresh. Większa: BindingList<T> / IBindingList "
                       "zgłasza zmiany listy automatycznie. Dla zmian właściwości elementów potrzebne "
                       "mogą być ich powiadomienia INotifyPropertyChanged; modyfikuj powiązanie na "
                       "wątku UI. Samo DataGridView.Refresh tylko odmalowuje kontrolkę, a samo "
                       "INotifyCollectionChanged nie zastępuje IBindingList w WinForms."),
             expect="List<T> nie zgłasza ListChanged; BindingSource.ResetBindings(false) lub CurrencyManager.Refresh; alternatywnie BindingList/IBindingList.")
]


def fill() -> None:
    register(_T)

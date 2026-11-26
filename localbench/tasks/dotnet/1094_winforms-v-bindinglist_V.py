"""winforms-v-bindinglist — WinForms: BindingList i powiadomienia o zmianie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-bindinglist", domain="winforms", tags=["statyczna"], difficulty=4,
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

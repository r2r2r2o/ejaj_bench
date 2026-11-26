"""mvvm-h-komenda-a-stan — MVVM: komenda a stan (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mvvm-h-komenda-a-stan', domain='mvvm', difficulty=3, tags=["edge", "statyczna"],
             title='MVVM: komenda a stan (H)',
             prompt='Przycisk polecenia jest aktywny, gdy brakuje wymaganych danych. Co jest brakujące w implementacji i jak powiązać dostępność ze stanem?',
             max_tokens=900,
             evaluator=must_have([
                 ['canexecute', 'canexecute'],
                 ['raisecanexecutechanged', 'canexecutechanged', 'powiadom', 'notyfikacj'],
                 ['wlasciwosc', 'właściwości', 'properc', 'stanu'],
                 ['viewmodel', 'model widoku'],
             ]),
             solution='Wzorzec polecenia ma DWIE części: `Execute` (co zrobić) i `CanExecute` (czy wolno). Jeśli przycisk jest aktywny mimo braku danych, to znaczy, że `CanExecute` zwraca zawsze true (albo nie jest podłączone do WŁAŚCIWOŚCI stanu). Poprawnie: `CanExecute` czyta właściwości `ViewModelu` (np. `CzyFormularzPoprawny`), a po każdej zmianie tych właściwości trzeba wywołać `RaiseCanExecuteChanged`, żeby widok ponownie zapytał o dostępność — bez tego przycisk zostaje w starym stanie. W WPF `CommandManager` odświeża to przy interakcji użytkownika, ale to zawodne (nie reaguje na zmiany z kodu), więc jawne powiadamianie jest regułą. Dodatkowo warto walidować dane W `ViewModel` (`INotifyDataErrorInfo`) i pokazywać błąd, zamiast tylko wyłączać przycisk — wyłączony przycisk bez wyjaśnienia jest mylący.',
             expect='Brakuje poprawnego `CanExecute` opartego na właściwościach stanu i wywołania `RaiseCanExecuteChanged` po każdej zmianie — inaczej przycisk zostaje w starym stanie.')
]


def fill() -> None:
    register(_T)

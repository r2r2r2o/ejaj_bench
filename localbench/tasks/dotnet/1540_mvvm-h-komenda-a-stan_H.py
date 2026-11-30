# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-h-komenda-a-stan
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""mvvm-h-komenda-a-stan — MVVM: komenda a stan (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mvvm-h-komenda-a-stan', domain='mvvm', level=4, tags=["edge", "statyczna"],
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
             expect="""Brakuje poprawnego `CanExecute` opartego na właściwościach stanu i wywołania `RaiseCanExecuteChanged` po każdej zmianie — inaczej przycisk zostaje w starym stanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: viewmodel, model widoku.""")
]


def fill() -> None:
    register(_T)

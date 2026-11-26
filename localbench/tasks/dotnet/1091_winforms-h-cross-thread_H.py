"""winforms-h-cross-thread — WinForms: aktualizacja UI z innego wątku (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-cross-thread", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: aktualizacja UI z innego wątku (hard)",
             prompt=(
                 "Wątek roboczy ustawia `label1.Text = \"gotowe\"` i dostaje "
                 "`InvalidOperationException: cross-thread operation not valid`.\n"
                 "a) Dlaczego WinForms tego zabrania?\n"
                 "b) Jak to zrobić poprawnie — podaj dwie metody?\n"
                 "c) Dlaczego `CheckForIllegalCrossThreadCalls = false` jest złym rozwiązaniem?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["wątk", "watk", "afx", "uchwyt"],
                 ["invoke", "begininvoke"],
                 ["isrequired", "invokerequired", "invoke required", "sprawdź"],
                 ["wyścig", "wyscig", "niestabiln", "ukrywa"],
             ]),
             solution=(
                 'a) Formant WinForms jest „przypięty” do wątku, który go utworzył '
                 '(handle + AFX thread). Modyfikacja z innego wątku może uszkodzić stan '
                 'kontrolki i spowodować wyścig.\n'
                 'b) Poprawne metody: (1) `Invoke`/`BeginInvoke` na kontrolce, '
                 '(1b) sprawdzić `InvokeRequired` przed wywołaniem; (2) `SynchronizationContext.Post/Send`, (3) `async/await` z '
                 ' `IProgress<T>` — wysłanie do wątku UI.\n'
                 'c) Wyłączenie kontroli (`CheckForIllegalCrossThreadCalls = false`) '
                 'tylko UKRYWA problem — wyścig i niestabilność zostają, a błędy stają '
                 'się losowe i trudne do odtworzenia.'
             ),
             expect="Kontrolka przypięta do wątku; Invoke/BeginInvoke + IsRequired; wyłączanie ukrywa wyścig.")
]


def fill() -> None:
    register(_T)

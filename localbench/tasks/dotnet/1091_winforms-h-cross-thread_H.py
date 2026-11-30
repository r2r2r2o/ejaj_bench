# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-h-cross-thread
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
"""winforms-h-cross-thread — WinForms: aktualizacja UI z innego wątku (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-cross-thread", domain="winforms", level=4, tags=["edge", "statyczna"],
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

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-pulapka-logika-w-codebehind
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mvvm-pulapka-logika-w-codebehind — MVVM: pułapka logiki w code-behind

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-pulapka-logika-w-codebehind", domain="mvvm", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="MVVM: pułapka logiki w code-behind",
             prompt=("Aplikacja WPF opisana jako MVVM ma w pliku widoku procedurę obsługi kliknięcia, "
                     "która zapisuje dane do bazy. Wyjaśnij, dlaczego to łamie wzorzec, jak "
                     "przenieść logikę do warstwy pośredniczącej — nazwij mechanizm wiązania akcji — "
                     "i co zyskujesz w testach jednostkowych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["code-behind", "codebehind", "kodzie za", "za widokiem"]],
                 [["command", "icommand", "relaycommand"]],
                 [["test", "testowaln", "unit test", "jednostkow"]],
                 [["viewmodel", "separacj", "rozdziel", "sprzezenie", "sprzęż"]],
             ]),
             expect="Logika biznesowa w code-behind jest nierozdzielna od widoku: nie da się jej "
                    "przetestować jednostkowo ani użyć w innym widoku. Przenieś ją do metody/komendy "
                    "w ViewModelu (ICommand), a widok niech tylko wywołuje komendę. Zysk: testy "
                    "jednostkowe bez UI i brak sprzężenia z kontrolkami.",
             solution="Code-behind wiąże logikę z UI — nie da się jej przetestować ani użyć ponownie. "
                      "Przenieś zapis do komendy w ViewModelu (ICommand), widok tylko wykonuje "
                      "Command=\"{Binding ZapiszCommand}\". Zyskujesz testy jednostkowe bez okna.")
]


def fill() -> None:
    register(_T)

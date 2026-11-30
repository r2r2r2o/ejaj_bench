# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-v-dialogresult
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
"""winforms-v-dialogresult — WinForms: okno zamyka się mimo błędnej walidacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-v-dialogresult", domain="winforms", tags=["statyczna"], level=5,
             title="WinForms: okno zamyka się mimo błędnej walidacji",
             prompt=(
                 "Okno dialogowe kończy pracę komunikatem sukcesu także po nieudanej walidacji. "
                 "Wyjaśnij przyczynę i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dialogresult"],
                 ["przycisk", "button", "acceptbutton"],
                 ["none", "dialogresult.none"],
                 ["closing", "formclosing", "zamykan"],
                 ["walidacj", "cancel", "anuluj"],
             ]),
             solution=(
                 "Przycisk ma ustawioną właściwość `DialogResult`, więc kliknięcie ustawia wynik "
                 "okna i automatycznie je zamyka — niezależnie od tego, co mówi WALIDACJA. Poprawka: "
                 "w obsłudze kliknięcia sprawdzić dane i przy błędzie ustawić `DialogResult = "
                 "DialogResult.NONE`, co anuluje zamknięcie; wynik ustawić dopiero po sukcesie. "
                 "Drugie miejsce kontroli to zdarzenie `FormClosing`, gdzie można przerwać zamykanie "
                 "przez `e.Cancel = True`. Warto też ustawić `AcceptButton` formularza, żeby Enter "
                 "szedł tą samą, sprawdzoną ścieżką."
             ),
             expect="DialogResult na przycisku zamyka okno; ustaw None i anuluj w FormClosing.")
]


def fill() -> None:
    register(_T)

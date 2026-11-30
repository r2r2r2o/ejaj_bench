# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-h-klawiatura-enter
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
"""winforms-h-klawiatura-enter — WinForms: Enter w polu tekstowym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-klawiatura-enter", domain="winforms", level=4, tags=["edge", "statyczna"],
             title="WinForms: Enter w polu tekstowym",
             prompt=(
                 "Formularz ma reagować na Enter w polu tekstowym, ale nie wysyłać formularza, gdy "
                 "użytkownik tylko przechodzi między polami. Opisz obsługę."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["keydown", "keypress", "keyup"],
                 ["handled", "suppres"],
                 ["multiline", "acceptsreturn", "jednolinijkow"],
                 ["processcmdkey", "isinputkey", "dialogresult"],
             ]),
             solution=("Jednolinijkowy TextBox może dostać Enter w KeyDown, np. gdy formularz "
                       "nie ma AcceptButton. W handlerze sprawdź Keys.Enter, ustaw SuppressKeyPress "
                       "i przejdź do kolejnego pola. Gdy AcceptButton obsługuje Enter wcześniej, "
                       "zmień tę konfigurację albo rozważ ProcessCmdKey/IsInputKey. DialogResult "
                       "określa wynik dialogu, a nie wybiera domyślnego przycisku. Multiline i "
                       "AcceptsReturn mają znaczenie dla wpisywania nowej linii."),
             expect="""Enter może trafić do KeyDown; uwzględnij AcceptButton i SuppressKeyPress, w razie potrzeby ProcessCmdKey.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: multiline, acceptsreturn, jednolinijkow.""")
]


def fill() -> None:
    register(_T)

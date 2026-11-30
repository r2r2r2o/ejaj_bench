# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-u-timer-reentrancy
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""winforms-u-timer-reentrancy — WinForms: timer szybszy niż obsługa

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-u-timer-reentrancy", domain="winforms", tags=["statyczna"], level=6,
             title="WinForms: timer szybszy niż obsługa",
             prompt=(
                 "Zdarzenie System.Windows.Forms.Timer odpala się co dwieście milisekund, a synchroniczna obsługa trwa czasem pół "
                 "sekundy. Opisz skutki i rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wątek", "watek", "message", "ui"],
                 ["stop", "start", "wyłącz", "wylacz", "flaga"],
                 ["tło", "tlo", "async", "await"],
                 ["opóźnien", "opoznien", "dryf", "lag", "pomijan", "gubion"],
             ]),
             solution=("System.Windows.Forms.Timer działa na wątku UI. Długi synchroniczny Tick "
                       "blokuje komunikaty i opóźnia następne wywołania; pomijane interwały nie "
                       "tworzą kolejki osobnego zdarzenia dla każdego okresu. To samo w sobie nie "
                       "jest reentrancy; może się ona pojawić przy DoEvents lub async Tick po await. "
                       "Przenieś długą pracę w tło i wróć z wynikiem na UI; użyj Stop/Start w finally "
                       "albo flagi, żeby nie rozpoczynać kolejnej pracy. Interwał nie gwarantuje "
                       "dokładnego harmonogramu."),
             expect="""Forms.Timer: blokada UI i pomijane/opóźnione takty, reentrancy tylko przy oddaniu sterowania; ogranicz nakładanie i przenieś pracę w tło.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stop, start, wyłącz, wylacz, flaga.""")
]


def fill() -> None:
    register(_T)

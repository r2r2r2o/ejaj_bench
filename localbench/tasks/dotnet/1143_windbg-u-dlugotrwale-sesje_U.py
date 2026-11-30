# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-u-dlugotrwale-sesje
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
"""windbg-u-dlugotrwale-sesje — WinDbg: proces działa tygodniami i powoli się psuje

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-u-dlugotrwale-sesje", domain="windbg", level=6,
             tags=["statyczna"],
             title="WinDbg: proces działa tygodniami i powoli się psuje",
             prompt=(
                 "Usługa działa bez przerwy tygodniami; z czasem zwalnia, pamięć rośnie, a po "
                 "ponownym uruchomieniu problem znika. Opisz, jak prowadzić obserwację i co brać "
                 "pod uwagę, żeby znaleźć przyczynę — także gdy pojedynczy zrzut nic nie pokazuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zrzut", "dump", "okresow", "co jakiś czas", "co jakis czas", "porownan"],
                 ["narast", "wzrost", "trend", "przyrost"],
                 ["sterta", "heap", "uchwyt", "handle", "zasob", "fragmentacj", "zbior"],
                 ["metryk", "monitor", "pomiar", "log", "obserwacj"],
                 ["restart", "próg", "progow", "zaplanowan", "obejśc", "obejsc", "tymczasow"],
             ]),
             solution=(
                 "Prowadzić OBSERWACJĘ w czasie: METRYKI i POMIAR trendu (pamięć, liczba "
                 "UCHWYTÓW/ZASOBÓW, czas odpowiedzi), a co jakiś CZAS ZRZUTY — najlepiej serię i "
                 "PORÓWNANIE między nimi, bo pojedynczy zrzut pokazuje stan, nie NARAST. Kluczowe "
                 "rozróżnienia: wzrost STERTY (obiekty trzymane) versus wzrost liczby UCHWYTÓW "
                 "versus FRAGMENTACJA pamięci — każdy wymaga innej poprawki; dodatkowo LOG z "
                 "okresów, gdy proces zwalnia. TYMCZASOWO: zaplanowany RESTART lub próg alarmowy "
                 "jako OBEJŚCIE, ale nie jako rozwiązanie. Wniosek: problemy „z czasem” diagnozuje "
                 "się trendem i porównaniem, a nie jednym zrzutem; i trzeba mieć plan awaryjny, "
                 "zanim przyczyna zostanie znaleziona."
             ),
             expect="Seria zrzutów i porównanie, trend metryk, rozróżnienie sterty/uchwytów/fragmentacji, restart jako obejście.")
]


def fill() -> None:
    register(_T)

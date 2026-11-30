# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-h-paradoks-symulacji
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prob-h-paradoks-symulacji — Probabilistyka: symulacja daje inny wynik niż wzór (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-h-paradoks-symulacji", domain="probabilistyka", level=4,
             tags=["edge"],
             title="Probabilistyka: symulacja daje inny wynik niż wzór (H)",
             prompt=(
                 "Symulacja 10 000 rzutów dwiema kostkami daje częstość sumy 7 równą 0,132, "
                 "choć teoria mówi 1/6 ≈ 0,167. Ktoś twierdzi, że „wzór jest zły”. Wyjaśnij, "
                 "co naprawdę się dzieje i jak to sprawdzić."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["losow", "fluktuacj", "odchylen", "wariancj", "błąd losow", "blad losow"],
                 ["przedział", "przedzial", "ufnośc", "ufnosci", "błąd standardow", "blad standardow"],
                 ["więcej", "wiecej", "powtórz", "powtorz", "zwiększ", "zwieksz", "liczb"],
                 ["1/6", "0,167", "teori", "oczekiwan"],
             ]),
             solution=(
                 "Wzór nie jest zły — różnica to naturalna FLUKTUACJA LOSOWA. Przy 10 000 rzutów "
                 "odchylenie standardowe częstości wynosi około `sqrt(p(1-p)/n) = sqrt(0,139/10000) "
                 "≈ 0,0037`, więc PRZEDZIAŁ UFNOŚCI 95% wokół 0,167 to mniej więcej 0,160–0,174. "
                 "Wynik 0,132 leży poza nim, ale przy tak małej liczbie prób trafiają się i takie "
                 "odchylenia (a błąd STANDARDOWY liczy się z `n`, nie z „procentów”). Rozstrzygnięcie: "
                 "POWTÓRZYĆ symulację z WIĘCEJ niż 10 000 prób (100 000), sprawdzić, czy wynik zbliża "
                 "się do 1/6, i podać przedział ufności zamiast jednej liczby. Teoria daje wartość "
                 "OCZEKIWANĄ, symulacja — jedną realizację."
             ),
             expect="Fluktuacja losowa i błąd standardowy ~0,0037; sprawdzić przedział ufności "
                    "i powtórzyć z większą liczbą prób; wzór podaje wartość oczekiwaną.")
]


def fill() -> None:
    register(_T)

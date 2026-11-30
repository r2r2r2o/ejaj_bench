# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-v-singleton-w-testach-rownoleglych
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-v-singleton-w-testach-rownoleglych — Wzorce: testy przechodzą pojedynczo, padają razem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-v-singleton-w-testach-rownoleglych", domain="wzorce",
             level=5,
             title="Wzorce: testy przechodzą pojedynczo, padają razem (V)",
             prompt=(
                 "Testy jednostkowe przechodzą, gdy uruchamiam je pojedynczo, a w całym pakiecie "
                 "kilka z nich pada w losowych miejscach. Kod produkcyjny używa singletonu do "
                 "konfiguracji i klienta HTTP. Wyjaśnij mechanizm i podaj poprawkę, która nie "
                 "polega na wyłączeniu równoległości."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "stanu", "stanem", "współdzielon", "wspoldzielon", "globaln"],
                 ["kolejnoś", "kolejnosc", "kolejnosc", "kolejności", "porzadek", "porządek"],
                 ["zanieczyszcz", "przeciek", "przenikanie", "wpływ jednego", "cudzy ślad",
                  "cudzy slad", "ślad", "slad"],
                 ["wstrzykiwan", "wstrzykiw", "wstrzykni", "dependency injection", "fabryk"],
                 ["izolacj", "niezależn", "niezalezn", "nowa instancj", "śwież", "swiez"],
             ]),
             solution=(
                 "Jedną hipotezą jest WSPÓŁDZIELONY, zmienny STAN singletonu lub klienta "
                 "HTTP w jednym procesie: test może zostawić konfigurację albo atrapę odpowiedzi, "
                 "a inny odczytać cudzy ślad. KOLEJNOŚĆ i przeplot operacji mogą wtedy wpływać "
                 "na wynik, lecz sam objaw nie dowodzi tej przyczyny; sprawdź zasięg obiektu, "
                 "zmiany stanu i ślady wykonania. Poprawka to WSTRZYKIWAĆ zależności i zapewnić "
                 "każdemu testowi ŚWIEŻĄ instancję stanu oraz izolowane atrapy klienta HTTP; "
                 "inną możliwością jest izolacja procesów i zasobów testowych. Sam reset "
                 "współdzielonego obiektu w fixture nie zapewnia izolacji testów równoległych: "
                 "drugi test może zmienić stan między resetem i użyciem przez pierwszy. "
                 "Reset może być użyteczny tylko z odpowiednią izolacją lub synchronizacją "
                 "całego okresu używania stanu; samo wyłączenie równoległości nie spełnia "
                 "warunku zadania."
             ),
             expect="Współdzielony stan singletona + kolejność testów = zależność. Wstrzykiwanie "
                    "zależności i świeża instancja na test.")
]


def fill() -> None:
    register(_T)

# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-regula-prawdziwa-ale-niespojna
# verifier_kind=abstention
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
"""wniosk-u-regula-prawdziwa-ale-niespojna — Wnioskowanie: reguła prawdziwa, która przeczy danym (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wniosk-u-regula-prawdziwa-ale-niespojna", domain="wnioskowanie",
             level=6,
             title="Wnioskowanie: reguła prawdziwa, która przeczy danym (U)",
             prompt=(
                 "Zbiór faktów: „Każdy pracownik ma przełożonego”. „Jeśli ktoś ma przełożonego, "
                 "to nie jest prezesem”. Z tego wynika, że „prezes nie jest pracownikiem”. "
                 "W firmie prezes JEST pracownikiem i nie ma przełożonego. Oceń, gdzie jest "
                 "błąd — w logice czy w założeniach."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["przesłank", "przeslank", "fakt", "zbiór faktów", "zbior faktow"],
                 ["logika poprawna", "wnioskowanie poprawne", "wnioskowanie jest poprawne",
                  "formalnie"],
                 ["sprzeczn", "sprzecznoś", "sprzeczny", "niespójn", "niespojn"],
                 ["prezes", "wyjątek", "wyjatek"],
                 ["odrzuc", "odrzuć", "odrzucenie", "zmieni", "popraw", "usun", "dodać wyjątek",
                  "dodac wyjatek"],
             ]),
             solution=(
                 "WNIOSKOWANIE jest poprawne, a problem jest w PRZESŁANKACH — zbiór FAKTÓW jest "
                 "SPRZECZNY. Z „każdy pracownik ma przełożonego” i „kto ma przełożonego, nie "
                 "jest prezesem” rzeczywiście WY-NI-KA, że prezes nie jest pracownikiem (modus "
                 "ponens na obu przesłankach). Ale firma mówi: prezes JEST pracownikiem i NIE MA "
                 "przełożonego. Zestaw: (a) każdy pracownik ma przełożonego, (b) prezes jest "
                 "pracownikiem → prezes ma przełożonego; (c) prezes nie ma przełożonego. (b) i "
                 "(c) są sprzeczne. Formalnie: ze sprzecznego zbioru przesłanek wynika "
                 "WSZYSTKO (ex falso quodlibet), więc „prezes nie jest pracownikiem” jest "
                 "prawdą wynikającą z fałszywych założeń — ale nie informacją o świecie. Co "
                 "zrobić: nie „naprawiać logiki”, tylko ODRZUCIĆ albo ZMIENIĆ przesłankę, która "
                 "nie odpowiada rzeczywistości. Zwykle jest to pierwsza: „każdy pracownik ma "
                 "przełożonego” nie jest regułą absolutną — wystarczy „każdy pracownik POZA "
                 "prezesem ma przełożonego” i cały zbiór staje się spójny, a wniosek znika. "
                 "Praktyczna reguła: gdy poprawny logicznie wniosek przeczy rzeczywistości, "
                 "błąd jest w założeniach — a nie w logice, której nie da się „poprawić”, żeby "
                 "uratować błędne dane."
             ),
             expect="Wnioskowanie poprawne, przesłanki sprzeczne; trzeba zmienić regułę (wyjątek "
                    "dla prezesa), nie logikę.")
]


def fill() -> None:
    register(_T)

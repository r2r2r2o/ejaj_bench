# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-h-singleton-a-watki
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
"""wzorce-h-singleton-a-watki — Wzorce: singleton a bezpieczeństwo wątków (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-h-singleton-a-watki', domain='wzorce', level=4, tags=["edge"],
             title='Wzorce: singleton a bezpieczeństwo wątków (H)',
             prompt='Singleton z leniwą inicjalizacją w wielu wątkach tworzy DWIE instancje. Jaki wzorzec i jaka konstrukcja języków to rozwiązują?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyścig', 'wyscig', 'null', 'sprawdzenie', 'równocześ', 'rownoczes'],
                 ['lock', 'synchroniz', 'blokad', 'lazy<t>', 'holder', 'konstruktorze statycznym', 'pole inicjalizowane raz'],
             ]),
             solution='Wyścig między sprawdzeniem null a utworzeniem pozwala wątkom stworzyć dwie instancje. Bezpieczne rozwiązanie: cały odczyt i inicjalizację chronić jedną blokadą lock; konstruktor jest prywatny. Alternatywnie użyć Lazy<T> w trybie bezpiecznym wątkowo lub holdera. Double-checked locking wymaga właściwej semantyki publikacji i pamięci dla danego języka.',
             expect='Wyścig sprawdzenia i utworzenia; poprawny lock na całym dostępie albo bezpieczny Lazy<T>/holder.')
]


def fill() -> None:
    register(_T)

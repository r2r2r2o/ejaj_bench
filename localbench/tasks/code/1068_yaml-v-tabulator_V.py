# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-tabulator
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-v-tabulator — YAML: tabulator psuje dokument (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='yaml-v-tabulator', domain='yaml',
             level=5,
             tags=[],
             title='YAML: tabulator psuje dokument (V)',
             prompt='Plik YAML w edytorze wygląda poprawnie, a parser zgłasza błąd wcięcia. Winne są znaki, których nie widać. Co to takiego i jak to naprawić hurtowo?',
             max_tokens=950,
             evaluator=must_have([
                 ['tabulator', 'tab', '\\t'],
                 ['spacj', 'spacja', 'odstęp', 'odstep'],
                 ['niedozwolon', 'nie wolno', 'zakazan', 'błąd wcięcia', 'blad wciecia'],
                 ['zamień', 'zamien', 'konwertuj', 'rozwiń', 'rozwin'],
             ]),
             solution='W YAML TABULATOR jest ZAKAZANY jako wcięcie składniowe: zamiast niego używaj SPACJI. ZAMIEŃ tylko tabulatory pełniące rolę wcięcia, zachowując tabulatory będące treścią cytowanych lub blokowych wartości. Dla wielu plików użyj narzędzia rozpoznającego kontekst lub sprawdzonego przeglądu, nie globalnego zastępowania. Ustaw edytor na spacje, a wynik sprawdź parserem i porównaj dane.',
             expect='Tabulator jest niedozwolony jako wcięcie. Zamień tylko taby wcięcia na spacje, zachowaj wartości skalarne i zweryfikuj wynik.')
]


def fill() -> None:
    register(_T)
